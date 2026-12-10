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


## Failure behaviour

| Trigger | Response | What the caller sees | Flag |
|---|---|---|---|
| The uploaded file is not a valid input file | Reject | A message explaining that the file type or format is unsupported. | `invalid_file` |
| A field does not parse or cannot be extracted reliably | Partial with a flag | The remaining extracted fields are returned; the uncertain field is null. | `field_parse_failed` |
| The model API is down | Retry | The system retries the request; if it remains unavailable, the caller sees an error message. | `model_api_unavailable` |
| The API returns HTTP 429 (too many requests) | Retry | The system waits and retries; if the limit persists, the caller sees a temporary-unavailability message. | `rate_limited` |
| The JSON response is invalid or cut off | Retry | The system retries once; if the response is still invalid, the caller sees an extraction error. | `invalid_model_json` |
| The input is longer than the model can read in one call | Reject | The caller sees a message that the notice is too long to process in one request. | `input_too_long` |


## Model plan

### Model
- Primary model: `gemini-3.1-flash-lite`.
- API provider: Google Gemini API.
- The model is used to extract structured placement information from notice text.

### Token budget and pricing
- Maximum input budget per run: 20,000 tokens.
- Maximum output budget per run: 2,000 tokens.
- Free tier: Google lists these model calls as free of charge within applicable free-tier limits.
- Paid Standard input rate: approximately INR 23.13 per 1 million tokens.
- Paid Standard output rate: approximately INR 138.75 per 1 million tokens.
- INR estimates use an approximate exchange rate and may change.

### Reuse and caching
- Reuse the same extraction prompt and output schema between calls.
- Reuse locally extracted PDF text where possible instead of extracting it repeatedly.
- Do not assume API-side prompt caching is available or guaranteed.

### Cheaper processing and fallback rule
- Use Python rules for file-type validation, empty-input checks, and input-length checks without calling the model.
- Use local PDF text extraction before calling Gemini.
- Send only the text needed for structured extraction.
- Do not automatically switch to another model if a request fails.
- Retry temporary API failures within a limited retry policy.
- Any alternative model must be tested and approved before use.


### Cost cap per run
- Set a maximum budget of INR 1 per run for paid Standard usage.
- Enforce the input and output token limits before and during generation.
- Stop processing when the token or cost budget is exceeded.
- Record actual token usage after each successful response.
