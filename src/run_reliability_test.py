"""
Run Prompt 4 reliability testing using the local Ollama model qwen3:4b.

This script performs 10 independent report-generation runs on the same
verified 30-case input. It does NOT use evaluation/answer_key.csv.
Outputs are saved under evaluation/reliability_runs/. After all runs finish,
run src/summarize_reliability_runs.py to produce the final
evaluation/reliability_testing.csv with schema-compliance checks.
"""

import csv
import json
import time
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RUNS = 10
MODEL = "qwen3:4b"
PROMPT_FILE = ROOT / "prompts" / "prompt_4_reporting_v1_2.txt"
OUT_DIR = ROOT / "evaluation" / "reliability_runs"
CSV_PATH = ROOT / "evaluation" / "reliability_testing.csv"
OLLAMA_URL = "http://localhost:11434/api/generate"

CATEGORIES = [
    "Sealing Defect",
    "Labelling Defect",
    "Cracking Defect",
    "Material Defect",
    "Packaging Damage",
]


def load_verified_input():
    """Build the compact verified input from existing Prompt 1-3 outputs."""
    p1 = json.loads((ROOT / "outputs" / "prompt1_extracted_records.json").read_text())
    p2 = json.loads((ROOT / "outputs" / "prompt2_grouped_complaints.json").read_text())
    p3 = json.loads((ROOT / "outputs" / "prompt3_verified_counts.json").read_text())
    test_cases = pd.read_csv(ROOT / "data" / "test_cases.csv")

    safety = [
        {
            "complaint_id": r["complaint_id"],
            "source": r["source"],
            "suspected_cause": r["suspected_cause"],
        }
        for r in p1
        if r["source"] == "Safety Incident Note"
    ]
    groups = [
        {
            "cause_category": g["cause_category"],
            "complaint_ids": g["complaint_ids"],
            "common_defect": g["common_defect"],
            "confidence": g["confidence"],
        }
        for g in p2["groups"]
    ]

    return {
        "company_name": "PlastiPro",
        "location": "Vadodara, Gujarat",
        "report_generation_date": "2026-12-09",
        "reporting_period": {
            "start_date": test_cases["date"].min(),
            "end_date": test_cases["date"].max(),
        },
        "total_complaints": 30,
        "classified_complaints": 29,
        "unclassified_complaints": p2["unclassified_complaints"],
        "cause_counts": p3["cause_counts"],
        "groups": groups,
        "safety_incidents": safety,
        "validation": {
            "original_total": p3["original_total"],
            "grouped_total": p3["grouped_total"],
            "total_accounted_for": p3["total_accounted_for"],
            "missing_ids": p3["missing_ids"],
            "duplicate_ids": p3["duplicate_ids"],
            "unexpected_ids": p3.get("unexpected_ids", []),
            "verification_status": p3["verification_status"],
        },
    }


def call_ollama(prompt):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "format": "json",
        "stream": False,
        "think": False,
        "options": {"temperature": 0.3, "num_predict": 5000},
    }
    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    start = time.time()
    with urllib.request.urlopen(request, timeout=600) as response:
        result = json.loads(response.read().decode("utf-8"))
    elapsed = round(time.time() - start, 1)
    return result.get("response", ""), elapsed


def extract_metrics(data, valid_ids):
    counts = {cat: {"count": 0, "percentage": ""} for cat in CATEGORIES}
    for item in data.get("root_cause_summary", []):
        cat = item.get("cause_category")
        if cat in counts:
            counts[cat] = {"count": item.get("count", 0), "percentage": item.get("percentage", "")}

    unclassified = data.get("unclassified_complaints", [])
    if not unclassified and "unclassified_total" in data:
        unclassified_count = data.get("unclassified_total", 0)
    else:
        unclassified_count = len(unclassified)

    validation = data.get("validation", {})
    missing = validation.get("missing_ids", [])
    duplicate = validation.get("duplicate_ids", [])
    unexpected = validation.get("unexpected_ids", [])

    report_ids = []
    for item in data.get("root_cause_summary", []):
        report_ids.extend(item.get("complaint_ids", []))
    for item in unclassified:
        if isinstance(item, dict):
            report_ids.append(item.get("complaint_id"))
        else:
            report_ids.append(item)
    bad_ids = sorted({cid for cid in report_ids if cid not in valid_ids})

    errors = []
    if bad_ids:
        errors.append("Hallucinated/unknown IDs: " + ", ".join(bad_ids))
    if data.get("total_complaints") != 30:
        errors.append(f"Total complaints was {data.get('total_complaints')}, expected 30")

    return {
        "counts": counts,
        "unclassified_count": unclassified_count,
        "missing_count": len(missing),
        "duplicate_count": len(duplicate),
        "unexpected_count": len(unexpected),
        "verification_status": validation.get("status", ""),
        "supervisor_approval": data.get("supervisor_approval", ""),
        "executive_summary": data.get("executive_summary", ""),
        "errors": "; ".join(errors) if errors else "None observed",
    }


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    prompt_template = PROMPT_FILE.read_text()
    report_input = load_verified_input()
    valid_ids = set(pd.read_csv(ROOT / "data" / "test_cases.csv")["complaint_id"])
    prompt = prompt_template + "\n\nVERIFIED INPUT DATA:\n" + json.dumps(report_input)

    rows = []
    for run in range(1, RUNS + 1):
        print(f"Running reliability test {run}/{RUNS} ...", flush=True)
        raw_response, elapsed = call_ollama(prompt)
        (OUT_DIR / f"run_{run:02d}_response.txt").write_text(raw_response)

        valid_json = False
        data = {}
        parse_error = ""
        try:
            data = json.loads(raw_response)
            valid_json = True
            (OUT_DIR / f"run_{run:02d}.json").write_text(json.dumps(data, indent=2) + "\n")
        except Exception as exc:
            parse_error = str(exc)

        if valid_json:
            metrics = extract_metrics(data, valid_ids)
        else:
            metrics = {
                "counts": {cat: {"count": "", "percentage": ""} for cat in CATEGORIES},
                "unclassified_count": "",
                "missing_count": "",
                "duplicate_count": "",
                "unexpected_count": "",
                "verification_status": "",
                "supervisor_approval": "",
                "executive_summary": "",
                "errors": "Invalid JSON: " + parse_error,
            }

        row = {
            "run_number": run,
            "model": MODEL,
            "prompt_version": "Prompt 4 v1.2",
            "elapsed_seconds": elapsed,
            "valid_json": valid_json,
            "total_complaints_processed": data.get("total_complaints", "") if valid_json else "",
            **{f"{cat.lower().replace(' ', '_')}_count": metrics["counts"][cat]["count"] for cat in CATEGORIES},
            "unclassified_count": metrics["unclassified_count"],
            "missing_ids": metrics["missing_count"],
            "duplicate_ids": metrics["duplicate_count"],
            "unexpected_ids": metrics["unexpected_count"],
            "verification_status": metrics["verification_status"],
            "supervisor_approval": metrics["supervisor_approval"],
            "executive_summary_excerpt": metrics["executive_summary"][:180],
            "errors_or_hallucinations": metrics["errors"],
        }
        rows.append(row)
        print(f"  run {run}: valid_json={valid_json}, elapsed={elapsed}s", flush=True)

    fieldnames = list(rows[0].keys())
    with CSV_PATH.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved {CSV_PATH}")
    print(f"Raw responses saved in {OUT_DIR}")


if __name__ == "__main__":
    main()
