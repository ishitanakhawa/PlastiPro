# Reliability Testing Summary

**Prompt tested:** Prompt 4 – Structured Incident Report Generation  
**Prompt version:** `prompts/prompt_4_reporting_v1_1.txt` (v1.1)  
**Model/tool:** Ollama local model `qwen3:4b`  
**Runs:** 10 independent runs  
**Input:** Same compact verified 30-case input derived from Prompt 1–3 outputs. The answer key was not used.  
**Raw evidence:** `evaluation/reliability_runs/run_01.json` … `run_10.json` and `run_XX_response.txt`

## Method

Each run sent the same Prompt 4 instructions plus the same verified input JSON to Ollama `qwen3:4b` with `format=json`, `think=false`, `temperature=0.3` and `num_predict=5000`. Responses were saved raw and then summarised by `src/summarize_reliability_runs.py` into `evaluation/reliability_testing.csv`.

## Headline Result

**Do the results remain consistent across 10 runs?**

**No — not fully.** The category counts were stable across all 10 runs, but the report structure and completeness were not consistent. Only 2 of 10 runs produced a fully compliant incident report; 6 runs returned an input-like JSON schema instead of the required report, and 2 runs produced a partial report that omitted PP080 and one safety flag.

## Run Outcomes

| Runs | Outcome | Notes |
|---|---|---|
| 1, 5 | Fully schema-compliant report | Valid JSON, correct counts, PP080 accounted as unclassified, all six safety incidents flagged, supervisor approval Pending. |
| 2, 3, 4, 7, 8, 9 | Valid JSON but schema non-compliant | Returned input-like fields (`cause_counts`, `groups`, etc.) instead of the required report fields such as `executive_summary`, `key_findings`, `recommended_actions`, `safety_incidents_flagged`, `human_review_required` and `supervisor_approval`. |
| 6, 10 | Partial report / schema non-compliant | Had `root_cause_summary` but omitted `report_title`, `executive_summary`, PP080/unclassified handling and safety flag PP066. |

## Consistency Checks

| Check | Result |
|---|---|
| Valid JSON produced | 10 / 10 |
| Fully schema-compliant report | 2 / 10 |
| Total complaints processed | 30 in all runs |
| Category counts | Consistent in all runs: Sealing 6, Labelling 6, Cracking 5, Material 6, Packaging Damage 6 |
| PP080 accounted for | 8 / 10 runs; omitted in runs 6 and 10 |
| Missing IDs reported | 0 in all runs where validation was present |
| Duplicate IDs reported | 0 in all runs where validation was present |
| Unexpected IDs reported | 0 in all runs where validation was present |
| Safety incidents flagged | All six in runs 1 and 5; PP066 missing in runs 6 and 10; not applicable in input-schema runs |
| Supervisor approval | Pending in report-producing runs 1, 5, 6 and 10; absent in input-schema runs |

## Errors and Hallucinations Observed

- No hallucinated complaint IDs were observed.
- No missing, duplicate or unexpected IDs were reported.
- Main errors were **schema non-compliance** and **omissions**:
  - Runs 2, 3, 4, 7, 8 and 9 echoed the input structure rather than generating the report.
  - Runs 6 and 10 omitted PP080/unclassified handling and failed to flag safety incident PP066.
- Executive summaries were produced only in the two fully compliant runs and were near-identical apart from formatting (`20%` vs `20.0%`).

## Interpretation

The verified counts themselves are stable, but Prompt 4 v1.1 is **not reliable enough with the local `qwen3:4b` model** to produce a consistent final report without additional validation or a stronger model. A production workflow should add a schema-validation gate after Prompt 4 and retry or escalate failures for human review.

## Recommendation

- Keep Prompt 4 output validation mandatory.
- Reject or retry any run that does not contain all required report keys.
- Specifically check that PP080/unclassified complaints and all Safety Incident Notes are present before supervisor review.
- If higher consistency is required, test Prompt 4 v1.1 on a stronger free-tier model and compare against these results.
