# Week 02 Progress Report

**Project:** Campus Placement Notice Extractor  
**Name:** Mahesh Chandra  
**Track:** Extract  
**Repository:** https://github.com/maheshchandr26/synkup-deploy-ai-mahesh-chandra

## 1. Work Completed

During Week 02, I continued improving the project specification and defining the expected behaviour of the Campus Placement Notice Extractor.

The following work was completed:

- Added a Boundaries section to `docs/spec.md`.
- Defined IN SCOPE, OUT OF SCOPE, and PROVISIONAL features.
- Clarified that the tool reports CGPA and eligibility requirements but does not make final candidate eligibility decisions.
- Moved application deadline extraction out of scope for the initial prototype.
- Added a Failure behaviour table covering six failure scenarios.
- Defined system responses, caller-visible messages, and individual flags for each failure.
- Added a Model plan documenting the Gemini model, token budgets, pricing estimates, reuse strategy, fallback rules, and cost cap.

## 2. Specification Improvements

The specification now covers:

- Project scope and boundaries.
- Failure handling for invalid files, parsing failures, API downtime, rate limits, invalid JSON, and oversized inputs.
- Model selection: `gemini-3.1-flash-lite`.
- Input and output token budgets.
- Estimated API costs and per-run cost cap.
- Reuse of extracted PDF text and prompt structure.

## 3. Independent Specification Review

**Status: Pending**

- Independent reviewer: Not yet confirmed.
- Reviewer track: Pending.
- Number of clarification questions: Pending.
- Reviewer's understanding of the tool: Pending.
- First three tests suggested by reviewer: Pending.
- Specification corrections based on independent feedback: Pending.

## 4. External Feedback

Feedback activities with the project owner and an alumnus or senior in technology are not yet confirmed.

- Project owner response: Pending.
- Alumnus/senior response: Pending.
- SynKup invitations: Pending.

## 5. GitHub Progress

The following commits were pushed successfully:

| Commit | Work |
|---|---|
| `70f3976` | Defined extractor boundaries |
| `8cab988` | Documented failure behaviour and model plan |

Repository: https://github.com/maheshchandr26/synkup-deploy-ai-mahesh-chandra

## 6. Remaining Work

- Obtain an independent review from a cohort member on another track.
- Record the number of clarification questions.
- Fix specification gaps identified during the review.
- Document the review in `docs/decisions.md` under "Spec review".
- Share the project overview with the owner and an alumnus/senior.
- Record actual feedback or explicitly document no reply.
- Complete and publish the Week 02 report on SynKup.

## 7. Next Week's Priorities

- Complete independent specification review.
- Improve requirements based on reviewer feedback.
- Clarify unresolved project decisions.
- Continue improving extraction reliability and failure handling.
- Prepare the prototype for demonstration.

## 8. Reflection

This week's work focused on making the project specification clearer and more reliable. Defining scope boundaries and failure behaviour helps prevent unrealistic expectations and makes the extractor easier to test.

The next priority is to validate whether someone unfamiliar with the project can understand its purpose and expected behaviour without additional explanation.