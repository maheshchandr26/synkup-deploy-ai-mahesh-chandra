
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from pypdf import PdfReader
from google import genai
from google.genai import types

from src.models import ExtractionResult


# Load environment configuration
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")


# Expected Gemini extraction structure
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
                },
                "required": [
                    "role_title",
                    "eligibility",
                    "qualification",
                    "minimum_cgpa",
                    "salary_ctc",
                    "stipend",
                    "location",
                ],
            },
        },
        "flags": {
            "type": "ARRAY",
            "items": {"type": "STRING"}
        },
    },
    "required": ["company_name", "job_roles", "flags"],
}


# Load external prompt
PROMPT = Path(__file__).with_name("prompt.txt").read_text(
    encoding="utf-8-sig"
)


def extract_pdf_text(pdf_path):
    reader = PdfReader(str(pdf_path))

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages.append(
            f"\n--- PAGE {page_number} ---\n{text}"
        )

    return "\n".join(pages)


def validate_output(data):
    required_top_level = [
        "company_name",
        "job_roles"
    ]

    for key in required_top_level:
        if key not in data:
            raise ValueError(f"Missing required key: {key}")

    if not isinstance(data["job_roles"], list):
        raise ValueError("job_roles must be a list")

    required_role_keys = [
        "role_title",
        "eligibility",
        "qualification",
        "minimum_cgpa",
        "salary_ctc",
        "stipend",
        "location",
    ]

    for index, role in enumerate(data["job_roles"]):
        if not isinstance(role, dict):
            raise ValueError(
                f"Job role {index} must be an object"
            )

        for key in required_role_keys:
            if key not in role:
                raise ValueError(
                    f"Missing key '{key}' in job role {index}"
                )

    # Create flags list if absent
    data.setdefault("flags", [])

    if not isinstance(data["flags"], list):
        raise ValueError("flags must be a list")

    # Add salary_missing flag if any role has no salary
    if any(
        role["salary_ctc"] is None
        for role in data["job_roles"]
    ):
        if "salary_missing" not in data["flags"]:
            data["flags"].append("salary_missing")

    return data


def extract_notice(pdf_path):
    if not API_KEY:
        raise RuntimeError(
            "GEMINI_API_KEY not found in .env"
        )

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    document_text = extract_pdf_text(pdf_path)

    if not document_text.strip():
        raise ValueError(
            "No extractable text found in this PDF"
        )

    client = genai.Client(api_key=API_KEY)

    # Initial Gemini request
    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPT + document_text,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=RESPONSE_SCHEMA,
            temperature=0,
        ),
    )

    # Validate the initial response using Pydantic
    try:
        extracted_data = ExtractionResult.model_validate_json(
            response.text or ""
        )

    except Exception as first_error:

        # Retry once with the validation error
        retry_prompt = (
            PROMPT
            + document_text
            + "\n\nYour previous response failed validation."
            + "\nCorrect the JSON using this validation error:"
            + str(first_error)
            + "\nReturn only valid JSON."
        )

        retry_response = client.models.generate_content(
            model=MODEL,
            contents=retry_prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=RESPONSE_SCHEMA,
                temperature=0,
            ),
        )

        # Validate the retry response
        try:
            extracted_data = ExtractionResult.model_validate_json(
                retry_response.text or ""
            )

        except Exception:
            return {
                "company_name": None,
                "job_roles": [],
                "flags": ["shape_invalid"],
            }

    # Apply existing business validation
    result = validate_output(extracted_data.model_dump())

    return result


if __name__ == "__main__":
    result = extract_notice(
        "01-inputs/chicmic_anonymized.pdf"
    )

    print(
        json.dumps(
            result,
            indent=4,
            ensure_ascii=False
        )
    )
