
import argparse
import json
import os
from pathlib import Path
from datetime import datetime, timezone

from dotenv import load_dotenv
from pypdf import PdfReader
from google import genai
from google.genai import types


# Load API configuration
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found in .env")


# Initialize Gemini
client = genai.Client(api_key=API_KEY)


# Expected extraction structure

RESPONSE_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "company_name": {
            "type": "STRING",
            "nullable": True
        },
        "job_roles": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "role_title": {"type": "STRING", "nullable": True},
                    "eligibility": {"type": "STRING", "nullable": True},
                    "qualification": {"type": "STRING", "nullable": True},
                    "minimum_cgpa": {"type": "STRING", "nullable": True},
                    "salary_ctc": {"type": "STRING", "nullable": True},
                    "stipend": {"type": "STRING", "nullable": True},
                    "location": {"type": "STRING", "nullable": True},
                    "application_deadline": {"type": "STRING", "nullable": True},
                },
                "required": [
                    "role_title",
                    "eligibility",
                    "qualification",
                    "minimum_cgpa",
                    "salary_ctc",
                    "stipend",
                    "location",
                    "application_deadline",
                ],
            },
        },
    },
    "required": ["company_name", "job_roles"],
}


PROMPT = """
You are a careful placement notice information extractor.

Extract information only from the supplied document text.

Rules:
1. Never invent missing information.
2. Use null when a field is not explicitly available.
3. Keep salary and stipend separate.
4. Do not confuse different job roles.
5. Do not assume one role's eligibility or salary applies to another.
6. Preserve salary figures and units exactly as written.
7. If multiple roles exist, create a separate entry for each role.
8. Do not use external knowledge.

Return only the requested structured JSON.

DOCUMENT TEXT:
"""


def extract_pdf_text(pdf_path):
    reader = PdfReader(str(pdf_path))

    pages = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages.append(f"\n--- PAGE {page_number} ---\n{text}")

    return "\n".join(pages)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", help="Path to placement notice PDF")
    args = parser.parse_args()

    pdf_path = Path(args.pdf)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    print(f"Reading: {pdf_path.name}")

    document_text = extract_pdf_text(pdf_path)

    if not document_text.strip():
        raise ValueError("No extractable text found in this PDF.")

    print(f"Extracted characters: {len(document_text)}")
    print(f"Model: {MODEL}")

    # First model API call
    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPT + document_text,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=RESPONSE_SCHEMA,
            temperature=0,
        ),
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    usage = response.usage_metadata

    result = {
        "source_file": pdf_path.name,
        "model": MODEL,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "raw_response_text": response.text,
        "token_usage": {
            "input_tokens": usage.prompt_token_count if usage else None,
            "output_tokens": usage.candidates_token_count if usage else None,
            "total_tokens": usage.total_token_count if usage else None,
        },
        "cost_inr": None,
        "cost_note": "Not calculated yet; verify applicable API pricing and billing tier.",
    }

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / f"{pdf_path.stem}_raw.json"

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    print("\nExtraction completed.")
    print(f"Saved output: {output_path}")
    print(f"Input tokens: {result['token_usage']['input_tokens']}")
    print(f"Output tokens: {result['token_usage']['output_tokens']}")
    print(f"Total tokens: {result['token_usage']['total_tokens']}")


if __name__ == "__main__":
    main()
