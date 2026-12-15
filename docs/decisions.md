# Field-Level Extraction Decisions

| Field | Extraction rule | Model choice | Why |
|---|---|---|---|
| company_name | Extract the explicitly stated company name; otherwise null. | Small | Usually a direct entity extraction task. |
| role_title | Extract each distinct job role separately. | Small | Role titles are generally explicitly stated. |
| eligibility | Preserve eligibility conditions without inventing requirements. | Large | Multiple conditions and role-specific rules can be complex. |
| qualification | Extract the stated degree or qualification requirements. | Small | Usually direct text extraction. |
| minimum_cgpa | Parse only an explicitly stated CGPA value; preserve decimal precision; otherwise null. | Python | Deterministic parsing avoids unnecessary model inference and rounding errors. |
| salary_ctc | Extract the salary or CTC exactly as written; otherwise null. | Small | Literal value extraction; preserve units and ranges. |
| stipend | Extract internship stipend separately from salary; otherwise null. | Small | Usually a direct value extraction task. |
| location | Extract the explicitly stated job location; otherwise null. | Small | Usually a direct entity extraction task. |
| flags | Add flags for missing or noteworthy extraction conditions using validation logic. | Python | Derived flags should follow deterministic application rules. |
