
import pytest

from src.extract import validate_output


def create_notice_data(salary_ctc=None):
    return {
        "company_name": "Example Company",
        "job_roles": [
            {
                "role_title": "Python Developer",
                "eligibility": "B.Tech or MCA",
                "qualification": "B.Tech or MCA",
                "minimum_cgpa": None,
                "salary_ctc": salary_ctc,
                "stipend": None,
                "location": None,
            }
        ],
        "flags": [],
    }


def test_missing_salary_returns_null():
    result = validate_output(create_notice_data())

    assert result["job_roles"][0]["salary_ctc"] is None


def test_missing_salary_adds_flag():
    result = validate_output(create_notice_data())

    assert "salary_missing" in result["flags"]


def test_missing_salary_is_not_invented():
    result = validate_output(create_notice_data())

    assert result["job_roles"][0]["salary_ctc"] is None
