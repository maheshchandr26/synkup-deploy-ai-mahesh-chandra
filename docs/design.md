# Campus Placement Notice Extractor - Design

## 1. Flow

1. Accept one placement notice PDF as input.
2. Extract text from the PDF using `pypdf`.
3. Send the extracted text and a structured extraction prompt to the Gemini API.
4. Receive the extracted information in JSON format.
5. Parse and validate the JSON output.
6. Return structured placement information, using `null` for missing or undecided values.

The extractor must not guess or invent information that is absent or unclear in the notice.

## 2. Components and Files

| Component | File | Responsibility |
|---|---|---|
| Input notices | `01-inputs/` | Store sample placement notice PDFs. |
| Extraction pipeline | `src/extract.py` | Handle PDF text extraction, Gemini calls, and output generation. |
| Environment configuration | `.env` | Store the Gemini API key and model configuration. |
| Specification | `docs/spec.md` | Define expected extractor behaviour and output. |
| Golden examples | `evals/golden/` | Store expected outputs for evaluation. |
| Tests | `tests/` | Check output structure and required keys. |

## 3. Rule or Model for Each Field

Gemini will identify and extract the following fields from the notice:

| Field | Extraction approach |
|---|---|
| Company name | Gemini |
| Job role(s) | Gemini |
| Eligibility criteria | Gemini |
| Qualification requirements | Gemini |
| Minimum CGPA | Gemini |
| Salary/CTC | Gemini |
| Stipend | Gemini |
| Job location | Gemini |

Python will handle PDF text extraction, JSON parsing, required-key checks, and basic output validation.

If a field is missing or unclear, its value will be `null` rather than an invented value. Missing salary information will also be represented using the `salary_missing` flag.


## 4. Output Checks

Before returning the result, the extractor will:

- Check that the output is valid JSON.
- Check that all required top-level and job-role keys exist.
- Check that missing or undecided values are represented as `null`.
- Check that the output follows the structure defined in `docs/spec.md`.
- Avoid treating uncertain information as confirmed facts.

A test will verify that every required key exists in the output.

## 5. Alternative Considered and Rejected

**Alternative: Rule-based extraction using regular expressions only.**

This approach was rejected because placement notices have different layouts, wording, and eligibility formats. Fixed patterns may fail to identify information across different notice formats.

A Gemini-based extraction approach was selected because it can interpret varied notice wording. Python validation will be used to check the resulting structure and reduce the risk of unreliable output.