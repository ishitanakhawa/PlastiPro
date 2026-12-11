# Reliability Testing Summary

**Prompt tested:** Prompt 4 – Structured Incident Report Generation  
**Prompt version:** `prompts/prompt_4_reporting_v1_2.txt` (v1.2)  
**Model/tool:** Ollama local model `qwen3:4b`  
**Runs:** 10 independent runs  
**Input:** Same compact verified 30-case input derived from Prompt 1–3 outputs. The answer key was not used.  
**Raw evidence:** `evaluation/reliability_runs/run_01.json` … `run_10.json` and `run_XX_response.txt`  
**Previous version:** Prompt 4 v1.1 results are archived in `evaluation/reliability_runs_v1_1/`, `evaluation/reliability_testing_v1_1.csv` and `evaluation/reliability_testing_summary_v1_1.md`.

## Method

Each run sent the same Prompt 4 v1.2 instructions plus the same verified input JSON to Ollama `qwen3:4b` with `format=json`, `think=false`, `temperature=0.3` and `num_predict=5000`. Responses were saved raw and then summarised by `src/summarize_reliability_runs.py` into `evaluation/reliability_testing.csv`.

Prompt 4 v1.2 added a strict output contract: report-only top-level keys, all five defect categories required in `root_cause_summary`, an `unclassified_complaints` array, `safety_incidents_flagged` objects with `complaint_id`, and expanded `validation` fields (`original_total`, `total_accounted_for`, `unexpected_ids`).

## Headline Result

**Do the results remain consistent across 10 runs?**

**Substantially improved, but not perfect.** All 10 runs produced valid JSON in the correct report structure — the input-schema echoing and omissions seen with v1.1 did not recur. Category counts, unclassified handling, safety flags and supervisor approval were identical in all 10 runs. However, only 1 of 10 runs contained every required key: 9 runs omitted `report_title` and `executive_summary`.

## Run Outcomes

| Runs | Outcome | Notes |
|---|---|---|
| 9 | Report-shaped JSON, 2 keys missing | All required report content present except `report_title` and `executive_summary`. Correct counts, PP080 unclassified, all six safety incidents flagged, supervisor approval Pending. |
| 1 (run 09) | Fully schema-compliant report | All required keys present; correct counts; PP080 unclassified; all six safety incidents flagged; supervisor approval Pending. |

## Consistency Checks

| Check | Result |
|---|---|
| Valid JSON produced | 10 / 10 |
| Report-shaped output (no input-schema echo) | 10 / 10 |
| Fully schema-compliant report (all required keys) | 1 / 10 |
| Total complaints processed | 30 in all runs |
| Category counts | Identical in all runs: Sealing 6, Labelling 6, Cracking 5, Material 6, Packaging Damage 6 |
| PP080 accounted for as unclassified | 10 / 10 runs |
| Safety incidents flagged | All six in all 10 runs |
| Supervisor approval | Pending in all 10 runs |
| Missing / duplicate / unexpected IDs | 0 reported in all runs |

## Errors and Hallucinations Observed

- No hallucinated complaint IDs were observed.
- No missing, duplicate or unexpected IDs were reported.
- No input-schema echoing occurred (the dominant v1.1 failure mode).
- Remaining error: 9/10 runs omitted the `report_title` and `executive_summary` keys entirely.

## Comparison with Prompt 4 v1.1

| Measure | v1.1 | v1.2 |
|---|---:|---:|
| Valid JSON | 10 / 10 | 10 / 10 |
| Input-schema echo runs | 6 / 10 | 0 / 10 |
| Runs omitting PP080 or safety flags | 2 / 10 | 0 / 10 |
| Fully schema-compliant reports | 2 / 10 | 1 / 10 |
| Stable category counts | Yes | Yes |

v1.2 eliminated the structural failures (echoed input, omitted complaints and safety flags) but did not improve strict key-level compliance, because the model now consistently drops `report_title` and `executive_summary`.

## Interpretation

Prompt 4 v1.2 is meaningfully more reliable with local `qwen3:4b`: every run now yields a usable report body with correct counts, complete ID coverage, unclassified handling, safety flags and pending approval. Strict key-level compliance is still inconsistent, so output validation remains mandatory — any run missing required keys should be retried or escalated for human review.

## Recommendation

- Keep the Prompt 4 output-validation gate mandatory; check for all required keys including `report_title` and `executive_summary`.
- Retry or escalate runs that omit required keys.
- If higher consistency is required, test Prompt 4 v1.2 on a stronger model and compare against these results.
