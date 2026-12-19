# TEST PLAN: what you test, how, and what "pass" means

**Runs on:** Manual local execution for now (`python -m pytest`).  
**Last full run:** 9 December 2026 â€” commit to be recorded after this task is committed.

## 1. What you test at each level

| Level | What it proves | Where | How many | Who runs it |
|---|---|---|---|---|
| Requirement tests | Missing salary is represented as null and flagged instead of being invented. | `tests/test_spec.py` | 3 (xfail) | Developer locally; CI integration pending. |
| Unit tests | Individual extraction components perform their intended functions. | `tests/` | Not implemented yet | Not applicable yet. |
| Shape tests | Invalid model output is rejected instead of being accepted as valid data. | `tests/` | Not implemented yet | Not applicable yet. |
| Evals | Extraction output can be compared with expected values for different notice types. | `evals/golden/` | 2 golden examples | Developer manually. |
| Failure tests | Defined failure scenarios are handled correctly. | `tests/test_failures.py` | Not implemented yet | Not applicable yet. |
| Regression tests | Previously fixed bugs do not return. | `tests/` | Not implemented yet | Not applicable yet. |

## 2. Requirement â†’ test

| Spec line | Test name | Status (xfail or pass) |
|---|---|---|
| A notice without salary must return `salary_ctc: null` and include the `salary_missing` flag. | `test_missing_salary_returns_null` | xfail |
| A notice without salary must include the `salary_missing` flag. | `test_missing_salary_adds_flag` | xfail |
| The extractor must not invent salary information when it is absent. | `test_missing_salary_is_not_invented` | xfail |

All three tests currently use `extract_notice()`, which has not yet been connected to an implemented extraction function.

## 3. Eval set

1. **Number of cases:** 2 golden examples.
   - Ordinary case: ChicMic placement notice (`evals/golden/ordinary.json`).
   - Awkward case: Grazitti placement notice (`evals/golden/awkward.json`).

2. **How they were chosen:** One ordinary placement notice and one more challenging notice with missing information.

3. **Expected values:** Stored in the golden JSON files. They must be checked against the original source notices rather than accepted solely because the model generated them.

4. **What is not tested:** Large-scale notice variation, conflicting eligibility, multiple-role edge cases, and systematic per-field accuracy.

## 4. Pass criteria for release

For the current prototype:

- All implemented tests should pass or be explicitly marked as expected failures until their behaviour is implemented.
- A notice without salary must return `salary_ctc: null`.
- The output must include the `salary_missing` flag when salary is absent.
- The extractor must not invent salary values.
- Golden evaluation outputs must be checked against their original source notices.

Quantitative accuracy thresholds will be defined after a larger evaluation set is available.

## 5. Known gaps

- The three requirement tests are not yet connected to the actual extraction implementation.
- Unit, shape, failure, and regression tests are not implemented yet.
- The original golden directory contains two examples; the expanded evaluation set now contains eight cases.
- Automated CI execution and `evals/score.py` are not yet verified.
- Missing and explicitly empty fields still need a project-owner decision.

These gaps are acceptable for the current prototype stage because the immediate goal is to establish measurable extraction requirements before expanding implementation and evaluation.

---

## AI draft â†’ my changes

- **Drafted with:** ChatGPT, using the project specification, existing tests, golden examples, and repository progress.

- **What I changed, and why:**
  - Limited requirement testing to the Extract track's missing-salary behaviour.
  - Separated implemented tests from future testing levels instead of claiming all testing layers already exist.
  - Kept release accuracy thresholds open until a larger evaluation set is available.

- **What the AI got wrong or missed here:** The initial test suggestions used an `extract_notice()` function that does not yet exist in the project. The tests currently fail as expected because the function is undefined.

- **The one line in this file I would defend hardest:** A missing salary must remain `null` and must never be replaced with an invented value.
## 6. Eight-case extraction evaluation (19 December 2026)

### Dataset

The evaluation set contains 8 cases in `evals/cases.json`:

| Case | Scenario |
|---|---|
| chicmic_ordinary | Ordinary placement notice |
| grazitti_awkward | Notice with missing company and salary information |
| dirty_missing_ctc | Missing salary |
| dirty_empty_location | Explicitly blank job location |
| dirty_changed_ctc_unit | Salary expressed in a different unit |
| dirty_split_company_name | Company name split across PDF text |
| dirty_second_role | Multiple job roles |
| dirty_hinglish_line | Hinglish eligibility text |

The expected outputs were prepared using the source PDFs. They cover company name, job-role count, role title, eligibility, qualification, minimum CGPA, salary/CTC, stipend, and location.

### Scoring method

- Script: `evals/score.py`
- Predictions: `evals/predictions.json`
- Comparison: field-level exact match after whitespace normalization.
- Missing values are compared as `null`.
- The script calls the extraction model for each case and compares its output with the expected output.

### Baseline results

**Overall exact match: 70/79 = 88.61%.**

| Field | Correct | Total | Accuracy |
|---|---:|---:|---:|
| Company name | 8 | 8 | 100.00% |
| Job roles count | 8 | 8 | 100.00% |
| Role title | 9 | 9 | 100.00% |
| Eligibility | 2 | 9 | 22.22% |
| Qualification | 8 | 9 | 88.89% |
| Minimum CGPA | 9 | 9 | 100.00% |
| Salary/CTC | 9 | 9 | 100.00% |
| Stipend | 9 | 9 | 100.00% |
| Location | 8 | 9 | 88.89% |

### Findings and limitations

1. Eligibility is the weakest field. Some outputs preserve the correct information but differ in wording, punctuation, or formatting. Exact-match scoring counts these as mismatches.
2. The blank-location case exposed an important extraction error: the model used the company's office location instead of returning null for the explicitly blank job location.
3. The Hinglish case exposed a qualification extraction issue: the pass-out percentage wording was included in the qualification field.
4. Minimum CGPA, salary/CTC, and stipend achieved 100% exact match on this evaluation set.
5. Eight cases are an initial baseline, not sufficient evidence of general performance across all placement notices.
6. Exact match measures textual agreement, not semantic equivalence. Future evaluation can add a separate semantic review, while retaining exact match for reproducibility.

### Evaluation status

### Evaluation status

- [x] Eight expected-output cases created.
- [x] Expected values specified from source PDFs.
- [x] Single pytest evaluation test implemented.
- [x] Evaluation scoring script executed.
- [x] Predictions saved for offline inspection.
- [x] Blank job-location regression test added.
- [x] Extraction test suite passed (13/13).
- [x] Field-level exact-match results documented.
- [ ] Further investigate eligibility extraction failures.

The evaluation pytest makes live extraction calls. Avoid rerunning it unnecessarily because it uses the Gemini API. Use the saved predictions for reviewing this completed run.

## Evaluation Set Report — 19 December 2026

### 1. Number of cases

n = 8.

### 2. Case selection

The evaluation set contains:
- Normal case: ChicMic placement notice.
- Edge case: Grazitti notice with complex eligibility and experience conditions.
- Failure/perturbation cases: six modified ChicMic notices covering missing CTC, blank location, changed CTC unit, split company name, multiple roles, and Hinglish eligibility.

Expected values were manually specified using the source PDFs.

### 3. Exact-match score per field

Scores are calculated using exact string/value comparison after whitespace normalization.

Record the output of `python -m evals.score` here.

### 4. What was not tested

- Generalization to unseen companies and job-notice formats.
- All possible PDF extraction/layout problems.
- Broad multilingual and regional-language variations.
- Semantic equivalence between differently worded eligibility statements.
- Production-scale throughput and reliability.
- Extraction accuracy across repeated runs and model versions.


