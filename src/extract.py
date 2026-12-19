
import json
import os
from pathlib import Path
import re
import time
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

def parse_minimum_cgpa(value):
    if not value:
        return None

    patterns = [
        r"(?:minimum|min)\s*CGPA\s*[:\-]?\s*(\d+(?:\.\d+)?)",
        r"CGPA\s*[:\-]?\s*(\d+(?:\.\d+)?)",
        r"(\d+(?:\.\d+)?)\s*CGPA",
    ]

    for pattern in patterns:
        match = re.search(pattern, value, re.IGNORECASE)
        if match:
            return match.group(1)

    return None
def sanitize_minimum_cgpa(extracted_value, document_text):
    """
    Keep a CGPA value only when the source explicitly supports it.
    A general percentage such as 60% must not become a CGPA.
    """
    source_cgpa = parse_minimum_cgpa(document_text)

    if source_cgpa is None or extracted_value is None:
        return None

    match = re.fullmatch(
        r"\s*(\d+(?:\.\d+)?)\s*(?:CGPA)?\s*",
        str(extracted_value),
        re.IGNORECASE,
    )

    if not match:
        return None

    if match.group(1) != source_cgpa:
        return None

    return source_cgpa
def has_explicitly_blank_location(document_text):
    """
    Detect an explicitly blank Location: field.

    Only matches a Location label whose value is empty
    on the same line.
    """
    pattern = r"(?im)^[ \t]*Location[ \t]*:[ \t]*$"
    return bool(re.search(pattern, document_text))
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



def extract_notice(pdf_path, metrics=None):
    total_start = time.perf_counter()

    if metrics is None:
        metrics = {}

    metrics.clear()
    metrics["api_seconds"] = 0.0
    metrics["validation_seconds"] = 0.0
    metrics["input_tokens"] = 0
    metrics["output_tokens"] = 0
    metrics["cached_tokens"] = 0

    if not API_KEY:
        raise RuntimeError("GEMINI_API_KEY not found in .env")

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    # Stage 1: PDF text extraction
    stage_start = time.perf_counter()
    document_text = extract_pdf_text(pdf_path)
    metrics["pdf_seconds"] = time.perf_counter() - stage_start

    if not document_text.strip():
        raise ValueError("No extractable text found in this PDF")

    client = genai.Client(api_key=API_KEY)

    def record_usage(response):
        usage = getattr(response, "usage_metadata", None)

        if usage is None:
            return

        metrics["input_tokens"] += (
            getattr(usage, "prompt_token_count", 0) or 0
        )
        metrics["output_tokens"] += (
            getattr(usage, "candidates_token_count", 0) or 0
        )
        metrics["cached_tokens"] += (
            getattr(usage, "cached_content_token_count", 0) or 0
        )

    # Stage 2: Initial Gemini request
    stage_start = time.perf_counter()

    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPT + document_text,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=RESPONSE_SCHEMA,
            temperature=0,
        ),
    )

    metrics["api_seconds"] += time.perf_counter() - stage_start
    record_usage(response)

    # Stage 3: Structured response validation
    stage_start = time.perf_counter()

    try:
        extracted_data = ExtractionResult.model_validate_json(
            response.text or ""
        )

    except Exception as first_error:

        retry_prompt = (
            PROMPT
            + document_text
            + "\n\nYour previous response failed validation."
            + "\nCorrect the JSON using this validation error:"
            + str(first_error)
            + "\nReturn only valid JSON."
        )

        # Retry Gemini request
        retry_start = time.perf_counter()

        retry_response = client.models.generate_content(
            model=MODEL,
            contents=retry_prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=RESPONSE_SCHEMA,
                temperature=0,
            ),
        )

        metrics["api_seconds"] += (
            time.perf_counter() - retry_start
        )
        record_usage(retry_response)

        try:
            extracted_data = ExtractionResult.model_validate_json(
                retry_response.text or ""
            )

        except Exception:
            metrics["validation_seconds"] = (
                time.perf_counter() - stage_start
            )
            metrics["total_seconds"] = (
                time.perf_counter() - total_start
            )

            return {
                "company_name": None,
                "job_roles": [],
                "flags": ["shape_invalid"],
            }

    metrics["validation_seconds"] = (
        time.perf_counter() - stage_start
    )

    # Stage 4: Business validation
    # Stage 4: Source-evidence validation
    stage_start = time.perf_counter()

    extracted_payload = extracted_data.model_dump()

    for role in extracted_payload["job_roles"]:
        role["minimum_cgpa"] = sanitize_minimum_cgpa(
            role["minimum_cgpa"],
            document_text,
        )

# Do not substitute company office address for a blank job location.
# Apply this document-level safeguard only for a single-role notice.
    if (
        len(extracted_payload["job_roles"]) == 1
        and has_explicitly_blank_location(document_text)
    ):
        extracted_payload["job_roles"][0]["location"] = None

    # Stage 5: Business validation
    business_start = time.perf_counter()

    result = validate_output(extracted_payload)

    metrics["business_validation_seconds"] = (
      time.perf_counter() - business_start
    )
    metrics["total_seconds"] = time.perf_counter() - total_start

    return result

    metrics["business_validation_seconds"] = (
        time.perf_counter() - stage_start
    )
    metrics["total_seconds"] = time.perf_counter() - total_start

    return result



if __name__ == "__main__":
    pdf_path = "01-inputs/chicmic_anonymized.pdf"

    for run_number in range(1, 3):
        metrics = {}

        result = extract_notice(pdf_path, metrics)

        print(f"\n--- RUN {run_number} ---")
        print("Result:")
        print(json.dumps(result, indent=4, ensure_ascii=False))

        print("\nPerformance and token usage:")
        print(json.dumps(metrics, indent=4))