
import json
from pathlib import Path

from src.extract import extract_notice


INPUT_PDF = Path("01-inputs/chicmic_anonymized.pdf")
RUN_COUNT = 5

OUTPUT_DIR = Path("outputs/repeatability")
RAW_RESULTS = OUTPUT_DIR / "chicmic_5_runs.json"

FINDINGS_FILE = Path("docs/findings.md")

FIELDS = [
    "company_name",
    "role_title",
    "eligibility",
    "qualification",
    "minimum_cgpa",
    "salary_ctc",
    "stipend",
    "location",
    "flags",
]


def get_field_value(result, field):
    if field == "company_name":
        return result.get("company_name")

    if field == "flags":
        return result.get("flags", [])

    return [
        role.get(field)
        for role in result.get("job_roles", [])
    ]


def canonical(value):
    return json.dumps(
        value,
        sort_keys=True,
        ensure_ascii=False,
    )


def main():
    if not INPUT_PDF.exists():
        raise FileNotFoundError(INPUT_PDF)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    results = []

    for run_number in range(1, RUN_COUNT + 1):
        print(f"Running extraction {run_number}/{RUN_COUNT}")

        result = extract_notice(INPUT_PDF)
        results.append(result)

    RAW_RESULTS.write_text(
        json.dumps(results, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    table = [
        "| Field | Stable? | Note |",
        "|---|---|---|",
    ]

    for field in FIELDS:
        values = [
            get_field_value(result, field)
            for result in results
        ]

        unique_values = {
            canonical(value)
            for value in values
        }

        stable = len(unique_values) == 1

        if stable:
            note = f"Same value in all {RUN_COUNT} runs."
        else:
            note = (
                f"{len(unique_values)} different values "
                f"across {RUN_COUNT} runs."
            )

        table.append(
            f"| {field} | {'Yes' if stable else 'No'} | {note} |"
        )

    section = "\n".join([
        "<!-- DAY15 REPEATABILITY START -->",
        "## Day 15 — Five-run extraction repeatability",
        "",
        f"**Input:** `{INPUT_PDF}`",
        f"**Runs:** {RUN_COUNT}",
        "",
        "### Field stability",
        "",
        *table,
        "",
        "### Observation",
        "",
        "Stability was measured by comparing the extracted field "
        "values across five independent Gemini requests. "
        "A stable field had identical values in every run. "
        "A varying field had more than one distinct value. "
        "This is an observation from one input, not proof of "
        "general model determinism.",
        "",
        f"**Raw results:** `{RAW_RESULTS}`",
        "<!-- DAY15 REPEATABILITY END -->",
    ])

    existing = FINDINGS_FILE.read_text(encoding="utf-8-sig")

    start_marker = "<!-- DAY15 REPEATABILITY START -->"
    end_marker = "<!-- DAY15 REPEATABILITY END -->"

    if start_marker in existing and end_marker in existing:
        before = existing.split(start_marker)[0]
        after = existing.split(end_marker, 1)[1]
        updated = before + section + after
    else:
        updated = existing.rstrip() + "\n\n" + section + "\n"

    FINDINGS_FILE.write_text(updated, encoding="utf-8")

    print("\nField stability:")
    print("\n".join(table))

    print(f"\nRaw results saved to: {RAW_RESULTS}")
    print(f"Findings updated: {FINDINGS_FILE}")


if __name__ == "__main__":
    main()
