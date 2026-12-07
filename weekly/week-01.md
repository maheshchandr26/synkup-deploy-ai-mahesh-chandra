# Week 01: Mahesh Chandra

## What I built this week

- Set up the Campus Placement Notice Extractor repository with Python project structure, dependencies, environment configuration, and a smoke test. Evidence: commit `8c49306`.
- Implemented the first Gemini-based extraction script using `gemini-3.1-flash-lite`. It extracts company name, job roles, eligibility, qualification, CGPA, salary, stipend, location, and application deadline. Evidence: `scripts/extract_v0.py`, commit `67a8fe4`.
- Saved a raw extraction result for the Grazitti notice, including model and token usage information. Evidence: `outputs/grazitti_anonymized_raw.json`, commit `45267ef`.
- Compared five placement notices and documented patterns, exceptions, and unresolved decisions. Evidence: `docs/DIFFERENCES.md`, commit `07f99dc`.
- Wrote the extractor specification and added two golden evaluation examples: ChicMic (ordinary) and Grazitti (awkward). Evidence: `docs/spec.md`, `evals/golden/ordinary.json`, `evals/golden/awkward.json`, commit `70dc1c2`.

## What broke, and what I did about it

- The initial Gemini model `gemini-2.5-flash` returned a 404 error. Another attempt with `gemini-3.5-flash-lite` returned repeated HTTP 503 errors. I switched to `gemini-3.1-flash-lite`, which successfully generated an extraction. Evidence: `docs/findings.md` and `scripts/extract_v0.py`.

## What I got wrong

- Initially, I underestimated how much placement notices differ in their structure and the way they present eligibility and compensation. Comparing five samples showed that one notice was not enough to understand the variation. I documented these differences in `docs/DIFFERENCES.md`.

## Where the model was confidently wrong

- Nothing this week that I have confirmed as a confidently wrong model answer. I checked the extracted fields against the source notices and kept unavailable values as `null`.

## Blocked

- Three decisions still need confirmation from the project owner:
  1. Whether missing and explicitly empty fields should be represented differently.
  2. Whether multiple roles should always be extracted as separate entries.
  3. How ambiguous or conflicting eligibility information should be represented.
- Evidence: `docs/findings.md`.
- Settled by: Project owner.

## Help I gave

- No contribution to another team member has been recorded this week.

## Growth

- No cohort posts, referrals, synKup bug reports, or ideas have been recorded this week.

## Next week

- Resolve the open questions with the project owner and update the findings.
- Define and implement a consistent structured output schema.
- Test extraction against more placement notices and compare results with the golden examples.

---

## AI draft → my changes

- **Drafted with:** ChatGPT, using the repository history, project notes, and completed work as evidence.
- **What I changed, and why:**
  - Kept the model failures specific to the Gemini versions actually tested instead of describing them vaguely.
  - Included the actual commit hashes and file paths so each major claim can be checked.
  - Kept unverified cohort and owner activities out of the report.
- **What the AI got wrong or missed here:** The draft may not capture every manual decision or activity I completed outside the repository. I need to verify those before submitting.
- **The one line in this file I would defend hardest:** I compared five placement notices because a single sample cannot reveal all the variations and exceptions in real placement data.