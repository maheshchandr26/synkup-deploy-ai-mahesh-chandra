
from src.extract import validate_output, parse_minimum_cgpa
from src import extract as extract_module

def test_extraction_output_has_all_required_keys():
    sample = {
        "company_name": "ChicMic Studios",
        "job_roles": [
            {
                "role_title": "QA, HTML",
                "eligibility": "B.Tech/BCA/MCA/MSC",
                "qualification": "B.Tech/BCA/MCA/MSC",
                "minimum_cgpa": None,
                "salary_ctc": "2.64 -3.6 LPA",
                "stipend": "10K per month",
                "location": "Mohali",
            }
        ],
    }

    result = validate_output(sample)

    assert "company_name" in result
    assert "job_roles" in result

    required_keys = [
        "role_title",
        "eligibility",
        "qualification",
        "minimum_cgpa",
        "salary_ctc",
        "stipend",
        "location",
    ]

    for role in result["job_roles"]:
        for key in required_keys:
            assert key in role

import pytest


def test_missing_top_level_key_is_rejected():
    invalid_data = {
        "company_name": "ChicMic Studios"
    }

    with pytest.raises(ValueError, match="job_roles"):
        validate_output(invalid_data)


def test_missing_role_key_is_rejected():
    invalid_data = {
        "company_name": "ChicMic Studios",
        "job_roles": [
            {
                "role_title": "QA",
                "eligibility": "BCA",
            }
        ],
    }

    with pytest.raises(ValueError, match="qualification"):
        validate_output(invalid_data)

class FakeModels:
    def __init__(self, responses):
        self.responses = responses
        self.calls = 0

    def generate_content(self, **kwargs):
        response = self.responses[self.calls]
        self.calls += 1
        return type("Response", (), {"text": response})()


def setup_fake_gemini(monkeypatch, tmp_path, responses):
    pdf_path = tmp_path / "notice.pdf"
    pdf_path.write_bytes(b"fake pdf")

    fake_models = FakeModels(responses)
    fake_client = type("Client", (), {"models": fake_models})()

    monkeypatch.setattr(extract_module, "API_KEY", "test-key")
    monkeypatch.setattr(
        extract_module, "extract_pdf_text", lambda path: "Sample notice"
    )
    monkeypatch.setattr(
        extract_module.genai, "Client", lambda api_key: fake_client
    )

    return pdf_path, fake_models


def test_invalid_response_retries_and_succeeds(monkeypatch, tmp_path):
    valid_json = """
    {
        "company_name": "Test Company",
        "job_roles": [{
            "role_title": "AI Developer",
            "eligibility": "Freshers",
            "qualification": "B.Tech",
            "minimum_cgpa": null,
            "salary_ctc": "5 LPA",
            "stipend": null,
            "location": "Mohali"
        }],
        "flags": []
    }
    """

    pdf_path, fake_models = setup_fake_gemini(
        monkeypatch,
        tmp_path,
        ['{"job_roles": "invalid"}', valid_json]
    )

    result = extract_module.extract_notice(pdf_path)

    assert result["company_name"] == "Test Company"
    assert result["job_roles"][0]["role_title"] == "AI Developer"
    assert fake_models.calls == 2


def test_invalid_response_after_retry_returns_shape_invalid(
    monkeypatch, tmp_path
):
    pdf_path, fake_models = setup_fake_gemini(
        monkeypatch,
        tmp_path,
        ['{"job_roles": "invalid"}', '{"job_roles": "still invalid"}']
    )

    result = extract_module.extract_notice(pdf_path)

    assert result == {
        "company_name": None,
        "job_roles": [],
        "flags": ["shape_invalid"],
    }
    assert fake_models.calls == 2
def test_cgpa_parsing():
    assert parse_minimum_cgpa("CGPA 7.5") == "7.5"
    assert parse_minimum_cgpa("7.5 CGPA") == "7.5"
    assert parse_minimum_cgpa("min CGPA: 8.25") == "8.25"
    assert parse_minimum_cgpa("6 LPA") is None
