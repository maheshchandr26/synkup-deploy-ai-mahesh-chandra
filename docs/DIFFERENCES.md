# Day 4 — Differences Across Five Placement Inputs

## 1. Side-by-side comparison

| Source | Company | Role(s) | Eligibility | Compensation | Location |
|---|---|---|---|---|---|
| Grazitti | **MISSING** | Associate Analyst – Cyber Security | CS/IT-related degree; fresher–1 year, up to 2 years considered | **MISSING** | Panchkula |
| ChicMic | ChicMic Studios | QA, HTML | 60% criteria; no backlogs | ₹2.64–3.6 LPA; ₹10,000/month stipend | Mohali |
| Mindseekers | Mindseekers | Business Development / Pre-Sales | B.Tech/BCA/BBA/MCA/MBA | ₹5.5–8 LPA, qualification-dependent | **NOT STATED** |
| Relinns | Relinns | Multiple technical and non-technical profiles | Varies by profile | ₹6 LPA; ₹20,000/month training stipend | **NOT CLEAR** |
| Besant | Besant Technologies | 9 advertised roles | **NOT STATED** | ₹3–8 LPA, role-dependent | Chennai, Bangalore, Online |

## 2. Patterns

- Salary appears in different forms: annual CTC, fixed plus variable components, monthly stipend, and broad advertised salary ranges.
- A document may describe one role or several profiles.
- Eligibility may be common to all candidates or vary by role.
- Location may be a single office, multiple cities, or a broad list of work locations.
- Missing information must remain missing; it must not be inferred from another section or company profile.
- Company identity and the hiring organization must not be inferred from partner-company lists.

## 3. Exceptions (source file and page/line)

1. **Grazitti — `grazitti_anonymized.pdf`, Page 1, Lines 2–6:** The role, experience and location are stated, but the company name, salary, stipend, CGPA and application deadline are not provided in the extracted job description. Do not infer missing values.

2. **ChicMic — `chicmic_anonymized.pdf`, Page 2, Lines 2–6:** The notice gives CTC, internship stipend and location separately. CTC is ₹2.64–3.6 LPA, while stipend is ₹10,000 per month for six months.

3. **ChicMic — `chicmic_anonymized.pdf`, Page 3, Lines 1–5:** Eligibility includes specific qualifications, 60% marks across the stated academic levels and no backlogs. These conditions should not be collapsed into a generic degree field.

4. **Mindseekers — `mindseekers_anonymized.pdf`, Page 2, Lines 5–8; Page 3, Lines 4–8:** The role is Business Development Executive / Pre-Sales Executive. Compensation differs by qualification, with separate fixed and variable components.

5. **Relinns — `relinns_anonymized.pdf`, Page 4, Lines 4–8; Page 5, Lines 1–13:** The document lists technical and non-technical profiles and gives a common package. The package must not automatically be treated as a different salary for every role.

6. **Relinns — `relinns_anonymized.pdf`, Page 8, Lines 2–6:** Eligibility distinguishes final-year students from other pursuing students who have a college No Objection Certificate.

7. **Besant — `besant_anonymized.pdf`, Page 5:** Salary ranges are presented by role. Do not treat the broad advertised range as one guaranteed salary for every role.

8. **Besant — `besant_anonymized.pdf`, Page 6:** Nine roles are advertised. This is a multi-role proposal, not a single-vacancy notice.

9. **Besant — `besant_anonymized.pdf`, Page 8:** Partner-company names/logos should not automatically be interpreted as the direct hiring company for each advertised role.

## 4. Needs an owner decision

- Should a multi-role document create one record per role or one parent record containing multiple roles?
- Should salary ranges and fixed/variable components be stored separately?
- Should monthly stipend and annual CTC always be separate fields?
- Should a broad recruitment proposal such as Besant be accepted as a placement notice, or flagged for review?
- Should a location such as "Chennai, Bangalore and online" be stored as multiple locations or as one original text value?
- Should missing application deadlines remain null, or should records without deadlines be flagged for manual review?
- What evidence is sufficient to identify the actual hiring company when a document contains partner-company names?

## 5. Extraction observations

- Preserve source wording and figures.
- Do not invent absent fields.
- Keep CTC, fixed pay, variable pay and stipend distinct.
- Support multiple roles and role-specific eligibility.
- Flag ambiguous or promotional information for review.
- Keep source file and page references for every extracted value where possible.
