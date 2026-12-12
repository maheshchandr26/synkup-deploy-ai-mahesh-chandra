
from src.extract import validate_output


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
