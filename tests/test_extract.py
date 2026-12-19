
from src.extract import validate_output, parse_minimum_cgpa
from src import extract as extract_module
from hypothesis import given, strategies as st
from src.batch import run_batch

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


def setup_fake_gemini(
    monkeypatch,
    tmp_path,
    responses,
    document_text="Sample notice",
):
    pdf_path = tmp_path / "notice.pdf"
    pdf_path.write_bytes(b"fake pdf")

    fake_models = FakeModels(responses)
    fake_client = type("Client", (), {"models": fake_models})()

    monkeypatch.setattr(extract_module, "API_KEY", "test-key")
    monkeypatch.setattr(
        extract_module,
        "extract_pdf_text",
        lambda path: document_text,
    )
    monkeypatch.setattr(
        extract_module.genai,
        "Client",
        lambda api_key: fake_client,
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

@given(
    salary=st.one_of(
        st.none(),
        st.text(max_size=30),
    )
)
def test_salary_missing_flag_property(salary):
    """
    Whenever any job role has salary_ctc=None,
    the output must contain salary_missing.
    """

    sample = {
        "company_name": "Test Company",
        "job_roles": [
            {
                "role_title": "AI Engineer",
                "eligibility": "Freshers",
                "qualification": "B.Tech",
                "minimum_cgpa": None,
                "salary_ctc": salary,
                "stipend": None,
                "location": "Mohali",
            }
        ],
        "flags": [],
    }

    result = validate_output(sample)

    if salary is None:
        assert "salary_missing" in result["flags"]
    else:
        assert "salary_missing" not in result["flags"]


def test_batch_skips_already_processed_files(tmp_path):
    input_dir = tmp_path / "inputs"
    output_dir = tmp_path / "outputs"
    manifest = tmp_path / "manifest.json"

    input_dir.mkdir()

    (input_dir / "first.pdf").write_bytes(b"first PDF")
    (input_dir / "second.pdf").write_bytes(b"second PDF")
    (input_dir / "duplicate.pdf").write_bytes(b"first PDF")

    calls = []

    def fake_extractor(pdf_path):
        calls.append(pdf_path.name)

        return {
            "company_name": "Test Company",
            "job_roles": [
                {"role_title": "AI Engineer"}
            ],
            "flags": [],
        }

    first = run_batch(
        input_dir,
        output_dir,
        manifest,
        extractor=fake_extractor,
    )

    second = run_batch(
        input_dir,
        output_dir,
        manifest,
        extractor=fake_extractor,
    )

    assert first["document_count"] == 2
    assert first["processed_count"] == 2
    assert first["skipped_count"] == 1

    assert second["document_count"] == 2
    assert second["processed_count"] == 0
    assert second["skipped_count"] == 3

    assert first["job_role_count"] == second["job_role_count"] == 2

    # Only two unique PDFs should have reached the extractor.
    assert len(calls) == 2
def test_percentage_requirement_is_not_extracted_as_minimum_cgpa(
    monkeypatch,
    tmp_path,
):
    response = """
    {
        "company_name": "ChicMic Studios",
        "job_roles": [{
            "role_title": "QA, HTML",
            "eligibility": "60% in graduation/post-graduation",
            "qualification": "B.Tech/BCA/MCA/MSC",
            "minimum_cgpa": "60%",
            "salary_ctc": "2.64 -3.6 LPA",
            "stipend": "10K per month",
            "location": "Mohali"
        }],
        "flags": []
    }
    """

    document_text = """
    Job Title: QA, HTML
    Pass out percentage of 60% in graduation/post-graduation
    and 10th, 12th.
    """

    pdf_path, _ = setup_fake_gemini(
        monkeypatch,
        tmp_path,
        [response],
        document_text=document_text,
    )

    result = extract_module.extract_notice(pdf_path)

    assert result["job_roles"][0]["minimum_cgpa"] is None
def test_explicitly_blank_location_is_detected():
    text = """
    Company Office: Mohali, Punjab
    Job Title: QA, HTML
    Location:
    Training is in office.
    """

    assert extract_module.has_explicitly_blank_location(text)


def test_non_empty_location_is_not_detected_as_blank():
    text = """
    Job Title: AI Developer
    Location: Mohali
    """

    assert not extract_module.has_explicitly_blank_location(text)


def test_blank_location_does_not_use_company_office_address(
    monkeypatch,
    tmp_path,
):
    response = """
    {
        "company_name": "ChicMic Studios",
        "job_roles": [{
            "role_title": "QA, HTML",
            "eligibility": "BCA",
            "qualification": "BCA",
            "minimum_cgpa": null,
            "salary_ctc": "2.64 -3.6 LPA",
            "stipend": "10K per month",
            "location": "Mohali, Punjab"
        }],
        "flags": []
    }
    """

    document_text = """
    Company Office: Mohali, Punjab
    Job Title: QA, HTML
    Location:
    """

    pdf_path, _ = setup_fake_gemini(
        monkeypatch,
        tmp_path,
        [response],
        document_text=document_text,
    )

    result = extract_module.extract_notice(pdf_path)

    assert result["job_roles"][0]["location"] is None
def test_hinglish_eligibility_and_qualification_are_separate(
    monkeypatch,
    tmp_path,
):
    response = """
    {
        "company_name": "ChicMic Studios",
        "job_roles": [{
            "role_title": "QA, HTML",
            "eligibility": "Candidates ko basic HTML aur testing ki knowledge honi chahiye. 60% in graduation/post-graduation. No backlogs.",
            "qualification": "B.Tech/BCA/MCA/MSC",
            "minimum_cgpa": null,
            "salary_ctc": "2.64 -3.6 LPA",
            "stipend": "10K per month",
            "location": "Mohali"
        }],
        "flags": []
    }
    """

    document_text = """
    Job Title: QA, HTML
    Candidates ko basic HTML aur testing ki knowledge honi chahiye.
    B.Tech/BCA/MCA/MSC
    Pass out percentage of 60% in graduation/post-graduation
    and 10th, 12th. No backlogs.
    Location: Mohali
    """

    pdf_path, _ = setup_fake_gemini(
        monkeypatch,
        tmp_path,
        [response],
        document_text=document_text,
    )

    result = extract_module.extract_notice(pdf_path)
    role = result["job_roles"][0]

    assert "Candidates ko basic HTML" in role["eligibility"]
    assert "60%" in role["eligibility"]
    assert "No backlogs" in role["eligibility"]
    assert role["qualification"] == "B.Tech/BCA/MCA/MSC"
    assert role["minimum_cgpa"] is None