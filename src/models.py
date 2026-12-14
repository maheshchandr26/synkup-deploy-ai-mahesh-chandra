from pydantic import BaseModel


class JobRole(BaseModel):
    role_title: str | None
    eligibility: str | None
    qualification: str | None
    minimum_cgpa: str | None
    salary_ctc: str | None
    stipend: str | None
    location: str | None


class ExtractionResult(BaseModel):
    company_name: str | None
    job_roles: list[JobRole]
    flags: list[str]