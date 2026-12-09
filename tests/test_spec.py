
import pytest


@pytest.mark.xfail(reason="Salary-missing behaviour is not implemented yet")
def test_missing_salary_returns_null():
    notice = "Hiring Python Developer. Eligibility: B.Tech or MCA."
    result = extract_notice(notice)

    assert result["job_roles"][0]["salary_ctc"] is None


@pytest.mark.xfail(reason="Salary-missing flag is not implemented yet")
def test_missing_salary_adds_flag():
    notice = "Hiring Python Developer. Eligibility: B.Tech or MCA."
    result = extract_notice(notice)

    assert "salary_missing" in result["flags"]


@pytest.mark.xfail(reason="Extractor must not invent missing salary")
def test_missing_salary_is_not_invented():
    notice = "Hiring Python Developer. Eligibility: B.Tech or MCA."
    result = extract_notice(notice)

    assert result["job_roles"][0]["salary_ctc"] is None
