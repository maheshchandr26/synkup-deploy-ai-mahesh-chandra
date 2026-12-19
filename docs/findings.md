
# Day 2 Findings â€” Campus Placement Notice Extractor

## 1. Purpose

This document records observations from three placement-related documents before implementation of the Campus Placement Notice Extractor.

The findings are divided into:
- Observed: Information explicitly present in the source documents.
- Assumed: Interpretations that need confirmation.
- Question: Information that should be clarified with the placement data owner.

The purpose is to understand the structure and variability of real placement documents without inventing missing information.

---

## 2. Input 1 â€” Grazitti Technologies

**Source:** Grazitti Technologies â€” Associate Analyst, Cyber Security
**Document type:** Job description
**Pages reviewed:** 1â€“2

### Observed
- The job title is Associate Analyst â€“ Cyber Security.
- Employment location is Panchkula, Haryana.
- Experience is listed as Freshersâ€“1 Year; candidates with up to 2 years may be considered.
- Bachelor's or Master's degree in Computer Science, IT, Computer Applications or a related technical discipline is required.
- The document contains detailed technical skills, tools, responsibilities and preferred certifications.
- No salary or CTC value is stated in the document.
- No application deadline is stated in the document.

### Assumed
- Salary may be communicated separately by the placement team or company.
- The experience range may be used as an eligibility criterion.
- The document appears to describe one specific job role.

These interpretations need confirmation.

### Questions
1. Should salary remain null when it is not mentioned in a placement document?
2. Should the extractor preserve the complete experience range, including the "up to 2 years may be considered" condition?
3. Are preferred certifications separate from mandatory eligibility criteria?

---

## 3. Input 2 â€” Mindseekers

**Source:** Mindseekers â€” Job Description
**Document type:** Job description
**Pages reviewed:** 1â€“3

### Observed
- The designation is Business Development Executive / Pre-Sales Executive.
- The document lists BTech (CSE, IT, etc.), BCA, BBA, MCA and MBA qualifications.
- It mentions freshers or experienced candidates, with preference for experienced candidates.
- Compensation differs by qualification:
  - Engineering / MBA / MCA: â‚¹8.0 LPA (â‚¹6.0 LPA fixed + â‚¹2.0 LPA variable).
  - BBA / BCA: â‚¹5.5 LPA (â‚¹4.5 LPA fixed + â‚¹1.0 LPA variable).
- The extracted text from some sections is unclear or incomplete.
- No application deadline is visible in the extracted content.

### Assumed
- The compensation categories appear to depend on the candidate's qualification.
- The document may be intended for multiple eligible degree groups under one designation.
- Some role details may be present in the original PDF but are not clearly represented in the extracted text.

These interpretations need confirmation.

### Questions
1. Should compensation be stored as separate qualification-based salary conditions?
2. How should the extractor handle text that is unreadable or incorrectly extracted from a PDF?
3. Should unclear fields be flagged for manual verification instead of being guessed?

---

## 4. Input 3 â€” Relinns Technologies

**Source:** Relinns â€” Placement Opportunity
**Document type:** Employment opportunity proposal with multiple job descriptions
**Pages reviewed:** 1â€“26

### Observed
- The document contains multiple technical and non-technical job profiles.
- Listed profiles include MEAN/MERN Developer, AI Engineer, Quality Assurance, Business Development, Graphic Design, Content Writer, Product Management, Project Management and Digital Marketing.
- The package section lists CTC of â‚¹6.00 LPA for both technical and non-technical profiles.
- The training stipend is â‚¹20,000 per month.
- The training period is six months.
- The AI Engineer job description appears on page 16.
- The AI Engineer profile mentions Python, AI/ML frameworks, NLP, APIs, data preprocessing, model evaluation and AI agents.
- Eligibility and employment conditions are described in separate sections.
- The document does not provide a clearly stated application deadline in the reviewed content.

### Assumed
- The common package information may apply to the listed profiles, but the exact applicability should be confirmed.
- One source document may need to produce multiple vacancy records.
- Some fields may be shared across all profiles, while others are specific to an individual role.

These interpretations need confirmation.

### Questions
1. Should one PDF containing multiple roles produce multiple extracted job records?
2. Should common salary and stipend information be attached to every role, or stored separately until applicability is confirmed?
3. How should the extractor represent shared eligibility and employment conditions?

---

## 5. Field Table â€” Three Inputs

| Field | Grazitti | Mindseekers | Relinns |
|---|---|---|---|
| Company | Grazitti Technologies | Mindseekers | Relinns |
| Job role | Associate Analyst â€“ Cyber Security | Business Development Executive / Pre-Sales Executive | Multiple roles, including AI Engineer |
| Location | Panchkula, Haryana | Not clearly available in extracted content | Not clearly available in reviewed sections |
| Salary / CTC | Not stated | â‚¹8 LPA / â‚¹5.5 LPA by qualification | â‚¹6 LPA listed for technical and non-technical |
| Eligibility | Bachelor's/Master's in a relevant technical discipline | Multiple degree categories | Final-year Bachelor's/Master's candidates can apply |
| Deadline | Not stated | Not stated in extracted content | Not stated in reviewed content |

**Note:** "Not stated" means the information was not found in the reviewed document content. It does not mean the value was explicitly provided as null or an empty field.

---

## 6. Initial Findings

1. Placement documents have different layouts and levels of detail.
2. A document may contain one job role or several job roles.
3. Compensation can be missing or conditional on candidate qualifications.
4. Eligibility criteria may include education, experience and other conditions.
5. Some PDF text may be difficult to extract accurately.
6. The extractor must not invent values for information that is absent or unclear.
7. Uncertain or unreadable information should be flagged for manual review.

---

## 7. Current Open Questions

- How should multiple roles in one document be represented?
- How should qualification-dependent compensation be stored?
- Should missing fields be represented differently from explicitly empty fields?
- Which fields are mandatory for the placement team's workflow?
- Who will verify extracted information when the source document is unclear?

---

## 8. Status

- [x] Three source documents reviewed.
- [x] Observations separated from assumptions.
- [x] Questions prepared for the data owner.
- [x] Initial field table created.
- [ ] Findings reviewed with the placement data owner.
- [ ] Remaining two input documents reviewed.


# Day 3 — First Gemini API Extraction

### Experiment
- **Input:** `grazitti_anonymized.pdf`
- **Model:** `gemini-3.1-flash-lite`
- **Input tokens:** 1,285
- **Output tokens:** 172
- **Total tokens:** 1,457
- **Status:** Successful API response

### Observed
1. Gemini extracted the job title, experience eligibility, educational qualification and employment location.
2. Salary, stipend, minimum CGPA and application deadline were returned as `null`.
3. The company name was returned as `null`.
4. PDF text inspection confirmed that the extracted document text does not contain the company name.
5. The model returned structured JSON matching the requested schema.

### Evaluation
- The missing company name is an input-document limitation, not a confirmed model error.
- The extraction must not infer a company name from the PDF filename.
- Fields absent from the source should remain `null`.
- The extracted values still require comparison with the original document before being treated as verified.

### Technical Note
The initial model `gemini-3.5-flash-lite` returned repeated HTTP 503 errors. Switching to `gemini-3.1-flash-lite` resulted in a successful extraction.

### Next Improvement
Investigate how trusted placement-cell metadata can supplement missing PDF information without mixing metadata with facts extracted from the document.
# Day 4 — Testing with Broken Inputs

## Experiment

**Clean input:** `01-inputs/chicmic_anonymized.pdf`  
**Company:** ChicMic Studios  
**Model:** `gemini-3.1-flash-lite`  
**Test variants:** 6  
**Results saved in:** `data/dirty/results.json`

Six deliberately modified versions of the clean placement notice were created. Each variant was passed through the existing extractor without correcting the input.

## Test Results

### 1. Missing CTC — `01_missing_ctc.pdf`

**Input change:** Removed the CTC field.

**Observed output:**
- `salary_ctc` returned as `null`.
- The `salary_missing` flag was added.
- Other fields, including company, role and location, were extracted.

**Label:** Correct handling of missing information.

### 2. Empty Location — `02_empty_location.pdf`

**Input change:** Kept the `Location:` label but removed its value.

**Observed output:**
- `location` returned as `Mohali, Punjab`.
- The document also mentions the company's office in Mohali, Punjab, elsewhere.
- The extractor may have used that other information to fill the empty location field.

**Label:** Potential cross-section inference; requires investigation.

### 3. Changed CTC Unit — `03_changed_ctc_unit.pdf`

**Input change:** Changed the CTC representation to `Rs 2,64,000 - Rs 3,60,000 p.a.`.

**Observed output:**
- The extractor returned `Rs 2,64,000 - Rs 3,60,000 p.a.`.
- The value was preserved in the salary field.
- No conversion to LPA was performed.

**Label:** Successful value capture; unit normalization not performed.

### 4. Line Break in Company Name — `04_split_company_name.pdf`

**Input change:** Split `ChicMic Studios` across two lines.

**Observed output:**
- The extractor returned `ChicMic Studios`.
- Other important fields were also extracted.

**Label:** Successful extraction despite line break.

### 5. Second Job Role — `05_second_role.pdf`

**Input change:** Added a second role titled `AI Developer`.

**Observed output:**
- Both `QA, HTML` and `AI Developer` were returned.
- The second role's eligibility, qualification, salary, stipend and location were `null`.
- The `salary_missing` flag was added.

**Label:** Multiple roles detected; second role has incomplete information.

### 6. Hinglish Line — `06_hinglish_line.pdf`

**Input change:** Added the Hinglish sentence: `Candidates ko basic HTML aur testing ki knowledge honi chahiye.`

**Observed output:**
- The extractor returned the existing English eligibility information.
- The added Hinglish sentence was not included in the eligibility field.
- No explicit language-related warning was returned.

**Label:** Hinglish information not captured.

## Initial Findings

1. The extractor correctly represented missing CTC as `null` and added a warning flag.
2. An empty location field may be populated using information elsewhere in the document. This needs investigation because the extractor should not invent or assume field values.
3. The extractor preserved a changed salary representation without normalizing its unit.
4. A company name split across lines was successfully reconstructed.
5. The extractor detected an additional job role, but fields absent for that role remained `null`.
6. The added Hinglish eligibility information was not captured.
7. Successful JSON generation does not necessarily mean every source detail was extracted correctly.

## Next Questions

1. Should information elsewhere in a document be allowed to populate an empty field?
2. Should salary values be normalized into a consistent unit, or preserved exactly as written?
3. How should the extractor flag incomplete information for an additional role?
4. Should mixed-language eligibility information be supported?

## Status

- [x] Six broken variants created in `data/dirty/`.
- [x] All six variants processed using the existing extractor.
- [x] Actual extraction results saved in `data/dirty/results.json`.
- [x] Observations and initial labels recorded.
- [ ] Broken-input findings reviewed before making extractor changes.


## Day 5 — Prompt and output validation experiment

### Objective
Test whether strengthening the prompt's anti-inference instruction reduces unsupported extracted values.

### Baseline
Three placement notices were processed using the original prompt:
- ChicMic: Successful extraction.
- Grazitti: Successful extraction; company_name, salary_ctc and stipend were null.
- Mindseekers: Successful extraction; two roles with separate salary packages.

Saved in `evals/prompt_comparison/before.json`.

### Prompt change
Replaced the first rule:

"Never invent missing information."

With:

"Never infer missing values from unrelated sections or general company descriptions. Extract a value only when it is explicitly supported by the document; otherwise use null."

All other prompt instructions remained unchanged.

### After experiment
- ChicMic: HTTP 503; comparison inconclusive.
- Grazitti: No observable change in extracted output.
- Mindseekers: No observable change in extracted output.

Saved in `evals/prompt_comparison/after.json`.

### Conclusion
The revised prompt produced no observable output improvement on the two successfully compared documents.

The ChicMic comparison could not be completed because of Gemini API unavailability.

More examples are required before concluding whether the revised instruction improves extraction reliability.

### Status
Experiment completed. No extractor logic changes made during this experiment.


## Day 14 — Performance, Token Usage and Cost

### Test setup
- Input: `chicmic_anonymized.pdf`
- Model: `gemini-3.1-flash-lite`
- Runs: 2
- Both runs produced identical extraction results.

### Performance results

| Metric | Run 1 | Run 2 |
|---|---:|---:|
| PDF extraction (s) | 0.10396 | 0.06230 |
| Gemini API (s) | 4.93620 | 5.28288 |
| Pydantic validation (s) | 0.000114 | 0.000028 |
| Business validation (s) | 0.000015 | 0.000011 |
| Total (s) | 5.51835 | 5.50028 |

Average total time: approximately 5.51 seconds.

Gemini API calls dominate execution time.

### Token usage

| Metric | Run 1 | Run 2 |
|---|---:|---:|
| Input tokens | 725 | 725 |
| Output tokens | 167 | 167 |
| Cached tokens | 0 | 0 |

### Cost estimate

Standard paid-tier pricing used:
- Input: $0.25 per million tokens.
- Output: $1.50 per million tokens.
- Cached input: $0.025 per million tokens.

Cost per run:

(725 × 0.25 + 167 × 1.50) / 1,000,000
= $0.00043175

Estimated cost per 1,000 similar extractions:
= $0.43175

The model's Free Tier lists input and output as free of charge.
Actual billing depends on the API project's billing tier.

### Observations
1. Both runs returned identical structured extraction results.
2. Gemini API latency was much higher than local processing time.
3. No cached tokens were reported.
4. PDF extraction and validation took very little time.
5. This is a two-run experiment on one PDF, not a general performance benchmark.

<!-- DAY15 REPEATABILITY START -->
## Day 15 — Five-run extraction repeatability

**Input:** `01-inputs\chicmic_anonymized.pdf`
**Runs:** 5

### Field stability

| Field | Stable? | Note |
|---|---|---|
| company_name | Yes | Same value in all 5 runs. |
| role_title | Yes | Same value in all 5 runs. |
| eligibility | Yes | Same value in all 5 runs. |
| qualification | Yes | Same value in all 5 runs. |
| minimum_cgpa | Yes | Same value in all 5 runs. |
| salary_ctc | Yes | Same value in all 5 runs. |
| stipend | Yes | Same value in all 5 runs. |
| location | Yes | Same value in all 5 runs. |
| flags | Yes | Same value in all 5 runs. |

### Observation

Stability was measured by comparing the extracted field values across five independent Gemini requests. A stable field had identical values in every run. A varying field had more than one distinct value. This is an observation from one input, not proof of general model determinism.

**Raw results:** `outputs\repeatability\chicmic_5_runs.json`
### Observation

All nine tracked fields remained stable across five independent extraction runs using the same ChicMic PDF. No variation was observed in the extracted company name, job details, salary, stipend, location or flags.

This indicates consistent output for this particular input and experiment. However, five identical runs do not establish that the model will always produce identical results for other placement notices.
<!-- DAY15 REPEATABILITY END -->
