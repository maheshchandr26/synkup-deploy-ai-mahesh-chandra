# Campus Placement Notice Extractor

The Campus Placement Notice Extractor is designed for placement coordinators who receive recruitment notices in different formats and need to extract important information into a consistent structure. Manually reviewing these notices takes time, and important details such as company name, role, eligibility, salary, location, and application deadline may be missing or presented inconsistently. The tool will extract available information and preserve missing fields rather than guessing or inventing values. **It will not make up information that is absent or unclear in the original notice.**

## Extract behaviour

- When a placement notice does not mention salary or CTC, the extractor must return `salary_ctc: null` and include `salary_missing` in the output flags.
- Missing information must not be replaced with guessed or invented values.
- Information that is absent or unclear in the source must not be presented as a confirmed fact.

## Golden evaluation examples

The following examples are based on real placement notices:

1. [Ordinary example — ChicMic](../evals/golden/ordinary.json)
2. [Awkward example — Grazitti](../evals/golden/awkward.json)

These examples preserve missing information as `null` rather than inventing values.

## OPEN — Owner decisions

- OPEN: Should missing and explicitly empty fields be represented differently in the final output?
- OPEN: Should multiple job roles in one notice always be extracted as separate entries?
- OPEN: How should ambiguous or conflicting eligibility information be represented?


## Boundaries

### IN SCOPE
- Extract company name, job role, eligibility criteria, and qualification requirements from placement notices.
- Extract salary/CTC, stipend, and location when available.
- Return null and appropriate flags when information is missing or unclear.
- Report CGPA requirements stated in the notice without deciding candidate eligibility.

### OUT OF SCOPE
- Application deadline extraction: Not essential for the initial 3-minute demo. Revisit if placement coordinators need deadline tracking.
- Candidate eligibility decisions: The tool cannot make final eligibility decisions. Revisit if explicit decision rules are approved.
- Automatic application submission: Requires user authorization and external portal integration. Revisit if an approved integration is needed.

### PROVISIONAL
- Handling notices containing multiple job roles separately.
- Resolving conflicting or ambiguous eligibility requirements.
- Distinguishing explicitly empty fields from missing fields.

### Decision ownership
The tool reports CGPA and eligibility requirements from the notice. The placement coordinator decides whether a student is eligible.

### Tempted by, not built
- Automatically recommending suitable jobs to students based on their academic profiles.
