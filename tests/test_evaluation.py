
import json
import re
from pathlib import Path

from src.extract import extract_notice

ROOT = Path(__file__).resolve().parents[1]
CASES_FILE = ROOT / "evals" / "cases.jsonl"


def normalize(value):
    return re.sub(r"\s+", " ", value).strip() if isinstance(value, str) else value


def test_all_evaluation_cases():
    cases = [
        json.loads(line)
        for line in CASES_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    errors = []

    for case in cases:
        pdf = ROOT / case["input"]["source_file"]
        expected = case["expected_output"]
        assert pdf.exists(), f"Missing PDF: {pdf}"

        actual = extract_notice(pdf)

        for field in ["company_name"]:
            if normalize(actual.get(field)) != normalize(expected.get(field)):
                errors.append(f"{case['case_id']}: {field} mismatch")

        expected_roles = expected["job_roles"]
        actual_roles = actual.get("job_roles", [])

        if len(expected_roles) != len(actual_roles):
            errors.append(f"{case['case_id']}: job_roles count mismatch")

        for i, role in enumerate(expected_roles):
            if i >= len(actual_roles):
                continue
            for field, value in role.items():
                if normalize(actual_roles[i].get(field)) != normalize(value):
                    errors.append(f"{case['case_id']}: role {i} {field} mismatch")

    assert not errors, "\n".join(errors)
