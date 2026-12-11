"""
Summarize saved reliability run outputs into evaluation/reliability_testing.csv.

This script does NOT call the AI model. It reads the raw run files created by
src/run_reliability_test.py and records genuine results only.
"""

import csv
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RUN_DIR = ROOT / "evaluation" / "reliability_runs"
BASIC_CSV = ROOT / "evaluation" / "reliability_testing.csv"
OUT_CSV = ROOT / "evaluation" / "reliability_testing.csv"
MODEL = "qwen3:4b"
PROMPT_VERSION = "Prompt 4 v1.2"

CATEGORIES = [
    "Sealing Defect",
    "Labelling Defect",
    "Cracking Defect",
    "Material Defect",
    "Packaging Damage",
]

REQUIRED_REPORT_KEYS = {
    "report_title",
    "company_name",
    "location",
    "report_generation_date",
    "reporting_period",
    "total_complaints",
    "executive_summary",
    "root_cause_summary",
    "key_findings",
    "recommended_actions",
    "validation",
    "safety_incidents_flagged",
    "unclassified_complaints",
    "human_review_required",
    "supervisor_approval",
}

EXPECTED_SAFETY_IDS = {"PP004", "PP055", "PP065", "PP066", "PP092", "PP104"}


def load_run(run_no):
    json_path = RUN_DIR / f"run_{run_no:02d}.json"
    response_path = RUN_DIR / f"run_{run_no:02d}_response.txt"
    if json_path.exists():
        return json.loads(json_path.read_text()), True, ""
    if response_path.exists():
        raw = response_path.read_text()
        try:
            return json.loads(raw), True, ""
        except Exception as exc:
            return {}, False, str(exc)
    return {}, False, "Run output not found"


def count_list(value):
    if isinstance(value, list):
        return len(value)
    if isinstance(value, int):
        return value
    return ""


def extract_counts(data):
    """Return category counts from either report or input-like schema."""
    source = data.get("root_cause_summary") or data.get("cause_counts") or []
    result = {cat: {"count": "", "percentage": ""} for cat in CATEGORIES}
    for item in source:
        cat = item.get("cause_category")
        if cat in result:
            result[cat] = {"count": item.get("count", ""), "percentage": item.get("percentage", "")}
    return result


def extract_ids(data):
    ids = []
    for key in ("root_cause_summary", "cause_counts"):
        for item in data.get(key, []) or []:
            ids.extend(item.get("complaint_ids", []) or [])
    for item in data.get("unclassified_complaints", []) or []:
        if isinstance(item, dict):
            ids.append(item.get("complaint_id"))
        else:
            ids.append(item)
    return [cid for cid in ids if cid]


def extract_safety_ids(data):
    flagged = data.get("safety_incidents_flagged", []) or []
    ids = []
    for item in flagged:
        if isinstance(item, dict):
            ids.append(item.get("complaint_id"))
        elif isinstance(item, str):
            ids.append(item.split(":", 1)[0].strip())
        else:
            ids.append(item)
    return {cid for cid in ids if cid}


def mentions_unclassified_pp080(data, raw_text):
    text = raw_text.lower()
    return "pp080" in text and ("unclassified" in text or "unclear" in text)


def main():
    valid_ids = set(pd.read_csv(ROOT / "data" / "test_cases.csv")["complaint_id"])

    # Preserve elapsed time / valid_json from the runner CSV if it exists.
    elapsed_by_run = {}
    valid_by_run = {}
    if BASIC_CSV.exists():
        # The basic CSV may have been overwritten by a previous summarize run;
        # still safe to read because run_number/elapsed/valid_json columns remain.
        try:
            with BASIC_CSV.open(newline="") as f:
                for row in csv.DictReader(f):
                    try:
                        elapsed_by_run[int(row["run_number"])] = row.get("elapsed_seconds", "")
                        valid_by_run[int(row["run_number"])] = row.get("valid_json", "")
                    except Exception:
                        pass
        except Exception:
            pass

    rows = []
    for run in range(1, 11):
        data, valid_json, parse_error = load_run(run)
        raw_text = json.dumps(data)
        schema_ok = REQUIRED_REPORT_KEYS.issubset(set(data.keys())) if valid_json else False
        counts = extract_counts(data)
        report_ids = extract_ids(data)
        bad_ids = sorted({cid for cid in report_ids if cid not in valid_ids})

        validation = data.get("validation", {}) or {}
        verification_status = validation.get("status") or validation.get("verification_status", "")
        missing = count_list(validation.get("missing_ids"))
        duplicate = count_list(validation.get("duplicate_ids"))
        unexpected = count_list(validation.get("unexpected_ids"))

        unclassified_list = data.get("unclassified_complaints", [])
        if isinstance(unclassified_list, list) and unclassified_list:
            unclassified_count = len(unclassified_list)
        elif mentions_unclassified_pp080(data, raw_text):
            unclassified_count = 1
        else:
            unclassified_count = 0

        safety_ids = extract_safety_ids(data)
        missing_safety = sorted(EXPECTED_SAFETY_IDS - safety_ids) if safety_ids else []

        accounted_ids = set(report_ids)
        if unclassified_count:
            accounted_ids.add("PP080")
        missing_accounted = sorted(valid_ids - accounted_ids)

        errors = []
        if not valid_json:
            errors.append("Invalid JSON: " + parse_error)
        elif not schema_ok:
            errors.append("Schema non-compliant: output did not contain required report keys")
        if bad_ids:
            errors.append("Hallucinated/unknown IDs: " + ", ".join(bad_ids))
        if missing_accounted:
            errors.append("Complaint IDs not accounted for: " + ", ".join(missing_accounted))
        if safety_ids and missing_safety:
            errors.append("Safety incidents not flagged: " + ", ".join(missing_safety))
        if data.get("total_complaints") not in (None, "", 30):
            errors.append(f"Total complaints was {data.get('total_complaints')}, expected 30")

        rows.append({
            "run_number": run,
            "model": MODEL,
            "prompt_version": PROMPT_VERSION,
            "elapsed_seconds": elapsed_by_run.get(run, ""),
            "valid_json": valid_by_run.get(run, valid_json),
            "report_schema_compliant": schema_ok,
            "total_complaints_processed": data.get("total_complaints", ""),
            **{f"{cat.lower().replace(' ', '_')}_count": counts[cat]["count"] for cat in CATEGORIES},
            **{f"{cat.lower().replace(' ', '_')}_percentage": counts[cat]["percentage"] for cat in CATEGORIES},
            "unclassified_count": unclassified_count,
            "missing_ids": missing,
            "duplicate_ids": duplicate,
            "unexpected_ids": unexpected,
            "verification_status": verification_status,
            "supervisor_approval": data.get("supervisor_approval", ""),
            "safety_incidents_flagged_count": len(safety_ids),
            "executive_summary_excerpt": str(data.get("executive_summary", ""))[:180],
            "errors_or_hallucinations": "; ".join(errors) if errors else "None observed",
        })

    fieldnames = list(rows[0].keys())
    with OUT_CSV.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved {OUT_CSV}")


if __name__ == "__main__":
    main()
