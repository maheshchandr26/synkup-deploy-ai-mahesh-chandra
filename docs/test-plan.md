# TEST PLAN: what you test, how, and what "pass" means

**Runs on:** Manual local execution for now (`python -m pytest`).  
**Last full run:** 9 December 2026 — commit to be recorded after this task is committed.

## 1. What you test at each level

| Level | What it proves | Where | How many | Who runs it |
|---|---|---|---|---|
| Requirement tests | Missing salary is represented as null and flagged instead of being invented. | `tests/test_spec.py` | 3 (xfail) | Developer locally; CI integration pending. |
| Unit tests | Individual extraction components perform their intended functions. | `tests/` | Not implemented yet | Not applicable yet. |
| Shape tests | Invalid model output is rejected instead of being accepted as valid data. | `tests/` | Not implemented yet | Not applicable yet. |
| Evals | Extraction output can be compared with expected values for different notice types. | `evals/golden/` | 2 golden examples | Developer manually. |
| Failure tests | Defined failure scenarios are handled correctly. | `tests/test_failures.py` | Not implemented yet | Not applicable yet. |
| Regression tests | Previously fixed bugs do not return. | `tests/` | Not implemented yet | Not applicable yet. |

## 2. Requirement → test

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
- Only two golden examples currently exist.
- Automated CI execution and `evals/score.py` are not yet verified.
- Missing and explicitly empty fields still need a project-owner decision.

These gaps are acceptable for the current prototype stage because the immediate goal is to establish measurable extraction requirements before expanding implementation and evaluation.

---

## AI draft → my changes

- **Drafted with:** ChatGPT, using the project specification, existing tests, golden examples, and repository progress.

- **What I changed, and why:**
  - Limited requirement testing to the Extract track's missing-salary behaviour.
  - Separated implemented tests from future testing levels instead of claiming all testing layers already exist.
  - Kept release accuracy thresholds open until a larger evaluation set is available.

- **What the AI got wrong or missed here:** The initial test suggestions used an `extract_notice()` function that does not yet exist in the project. The tests currently fail as expected because the function is undefined.

- **The one line in this file I would defend hardest:** A missing salary must remain `null` and must never be replaced with an invented value.