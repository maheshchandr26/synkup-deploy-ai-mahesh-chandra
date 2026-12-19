
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
cases = [json.loads(x) for x in (ROOT / "evals/cases.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
predictions = {x["case_id"]: x["prediction"] for x in json.loads((ROOT / "evals/predictions.json").read_text(encoding="utf-8"))}
fields = ["company_name", "job_roles_count", "role_title", "eligibility", "qualification", "minimum_cgpa", "salary_ctc", "stipend", "location"]
scores = {f: [0, 0] for f in fields}
norm = lambda v: re.sub(r"\s+", " ", v).strip() if isinstance(v, str) else v

for case in cases:
    expected = case["expected_output"]
    actual = predictions[case["case_id"]]
    pairs = [("company_name", expected["company_name"], actual.get("company_name")),
             ("job_roles_count", len(expected["job_roles"]), len(actual.get("job_roles", [])))]
    for i, role in enumerate(expected["job_roles"]):
        got = actual.get("job_roles", [])
        pairs.extend((f, v, got[i].get(f) if i < len(got) else None) for f, v in role.items())
    for field, exp, act in pairs:
        scores[field][1] += 1
        scores[field][0] += norm(exp) == norm(act)

print(f"Evaluation: n={len(cases)}")
for field, (correct, total) in scores.items():
    print(f"{field:20} {correct}/{total} ({100*correct/total:.2f}%)")
