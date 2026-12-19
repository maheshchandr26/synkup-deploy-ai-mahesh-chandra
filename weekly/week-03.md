# Week 03 — Campus Placement Notice Extractor

## Project Details

- **Project:** Campus Placement Notice Extractor
- **Official Track:** Extract
- **Developer:** Mahesh Chandra
- **GitHub Repository:** https://github.com/maheshchandr26/synkup-deploy-ai-mahesh-chandra
- **Technology Stack:** Python, Gemini API, PyPDF, Pydantic, pytest
- **Configured Model:** gemini-3.1-flash-lite

## Work Completed

### 1. GitHub Actions CI

- Added GitHub Actions workflow at `.github/workflows/tests.yml`.
- Configured automated testing on every push to `main` and pull requests targeting `main`.
- Added Python 3.13 setup.
- Added dependency installation through `requirements.txt`.
- Configured automated execution using `python -m pytest -q`.
- Resolved the initial CI dependency configuration error.

**Result:** GitHub Actions successfully completed the Python Tests workflow.

**Latest successful commit:** `03839dd` — fix: correct CI dependency installation.

### 2. Extraction Repeatability Experiment

Ran the same ChicMic placement notice five times using Gemini.

Compared nine fields:

| Field | Stable? |
|---|---|
| company_name | Yes |
| role_title | Yes |
| eligibility | Yes |
| qualification | Yes |
| minimum_cgpa | Yes |
| salary_ctc | Yes |
| stipend | Yes |
| location | Yes |
| flags | Yes |

**Result:** All nine fields returned identical values across five runs.

This demonstrates consistent output for the tested ChicMic notice, but does not establish that every placement notice will always produce identical results.

### 3. Project Dependencies

Created `requirements.txt` containing:

- google-genai
- pypdf
- python-dotenv
- pydantic
- pytest
- hypothesis

### 4. Existing Project Testing

The previously verified test suite contained 10 passing tests following the Day 14 implementation.

The project includes tests for extraction validation, CGPA parsing and model-response retry behaviour.

## Under Broke

The initial GitHub Actions workflow failed because the repository did not contain the dependency file required by the setup-python caching configuration.

The issue was resolved by adding `requirements.txt` and updating the workflow to install dependencies explicitly without pip caching.

The subsequent GitHub Actions run completed successfully.

## Usability Testing

The README-based 15-minute usability test is pending.

The tester, actual stopping points, timestamps and usability problems must be recorded after the test is conducted.

## Fixes

The CI dependency configuration issue was resolved.

The two highest-priority problems from the required README usability test are still to be identified and fixed.

## Deliverables

- `.github/workflows/tests.yml`
- `requirements.txt`
- Five-run extraction repeatability results
- Updated `docs/findings.md` with the stability table
- GitHub Actions CI successfully executed
- GitHub repository updated on the `main` branch

## Next Steps

1. Conduct a 15-minute README-based usability test with another person.
2. Record at least four timestamps and all observed stopping points.
3. Fix the two most important usability problems.
4. Push the fixes to GitHub.
5. Complete and publish the Week 03 report on SynKup.
6. Prepare the required DocVault documents for the mid-point review.