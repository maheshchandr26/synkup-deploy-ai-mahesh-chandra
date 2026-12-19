# Hallucination Findings

## Finding 1: Percentage incorrectly extracted as minimum CGPA

- PDF: data/dirty/05_second_role.pdf
- Field: minimum_cgpa
- Source evidence: "Pass out percentage of 60% in graduation/post-graduation and 10th, 12th."
- Incorrect extracted value: "60%"
- Expected value: null
- Why it initially looked correct: The document contains the number 60%, but it describes an academic percentage requirement, not a CGPA.
- Impact: Downstream systems may incorrectly interpret a percentage requirement as a CGPA cutoff.

## Finding 2: Company office location incorrectly used as job location

- PDF: data/dirty/02_empty_location.pdf
- Field: location
- Source evidence: "Office in Mohali, Punjab" in the company description; the job's "Location:" field is blank.
- Incorrect extracted value: "Mohali, Punjab"
- Expected value: null
- Why it initially looked correct: Mohali is genuinely mentioned in the PDF, but only as the company office location.
- Impact: A placement coordinator may communicate an unsupported job location.

## Summary

Two unsupported field values were identified in six dirty PDF extraction runs:
1. 60% extracted as minimum CGPA.
2. Company office location extracted as job location.
