# PlastiPro Improvement Log

This log records issues found during evaluation and the improvements made or recommended. Each iteration changes one thing at a time where possible.

## Iteration 1 – Missing-information handling in Prompt 1

- **Issue identified:** Earlier 10-case evaluation found PP032 used "Customer" as the reporter and PP014 treated a populated location as missing.
- **Original behaviour:** Reporter and missing-information fields could be handled inconsistently.
- **Improvement made:** Created `prompts/prompt_1_extraction_v1_1.txt` with explicit rules: do not use generic labels such as "Customer" as a name; use `null` for missing information; describe ambiguity in `missing_information`.
- **Reason:** Prevent invented or misleading reporter details and make uncertainty visible.
- **Result:** The 30-case Prompt 1 output uses `who: null` for all records and records missing reporter information; populated fields such as location are not marked missing.
- **Evidence:** `outputs/prompt1_extracted_records.json`, `evaluation/prompt1_evaluation.txt`.

## Iteration 2 – Prompt 4 report metadata

- **Issue identified:** Prompt 4 evaluation found company name and report generation date were requested but missing or null in the output.
- **Original behaviour:** `report_generation_date` was `null` in the original JSON copy.
- **Improvement made:** Created `prompts/prompt_4_reporting_v1_1.txt` adding `company_name` and `report_generation_date` to the required output format and instructing the model to use the actual generation date.
- **Reason:** Make the incident report self-contained and auditable.
- **Result:** `outputs/prompt4_final_incident_report.json` now includes `report_generation_date: "2026-12-09"`; the original `.md` file is preserved unchanged.
- **Evidence:** `evaluation/prompt4_evaluation.txt`, `outputs/prompt4_final_incident_report.json`.

## Iteration 3 – Ambiguous complaint PP080

- **Issue identified:** PP080 says only "Some containers broke during normal handling" and could fit Cracking Defect, Material Defect or Packaging Damage.
- **Original behaviour:** Risk of forcing a category just to match the answer key.
- **Improvement made:** Kept the AI output unchanged; documented PP080 as genuinely ambiguous and marked it for human review. Prompt 1 v1.1 now explicitly chooses `Unclear` when evidence could fit more than one category.
- **Reason:** Avoid unsupported classifications in a quality/safety workflow.
- **Result:** PP080 remains unclassified; Cracking Defect count is 5 and Unclassified is 1, while total complaints remain 30.
- **Evidence:** `evaluation/pp080_case_analysis.md`, `outputs/prompt2_grouped_complaints.json`, `outputs/prompt3_verified_counts.json`, `evaluation/pivot_verification.xlsx`.

## Iteration 4 – Evaluation evidence completion

- **Issue identified:** `outputs/ranked_cause_table.csv` and `evaluation/pivot_verification.xlsx` were empty; `evaluation/evaluation_scoring_sheet.xlsx` was a blank template.
- **Original behaviour:** Required deliverables were missing or incomplete.
- **Improvement made:** Generated the ranked cause table from verified Prompt 3 results, built a formula-based pivot verification workbook, and completed the scoring workbook using actual outputs.
- **Reason:** Provide auditable evaluation evidence for submission.
- **Result:** All three files now contain completed data/formulas.
- **Evidence:** `outputs/ranked_cause_table.csv`, `evaluation/pivot_verification.xlsx`, `evaluation/evaluation_scoring_sheet.xlsx`.

## Iteration 5 – Workflow validation gates

- **Issue identified:** The original flowchart did not show validation gates after each prompt or justify human checkpoints.
- **Original behaviour:** Workflow was linear with only final human review.
- **Improvement made:** Updated `outputs/workflow_flowchart.md` and created editable `outputs/workflow_flowchart.drawio` with Validation Gates 1–3, failure paths and human-review points.
- **Reason:** Match the assignment requirement for stage-by-stage validation and oversight.
- **Result:** Workflow now shows where failures return for correction and where human review is mandatory.
- **Evidence:** `outputs/workflow_flowchart.md`, `outputs/workflow_flowchart.drawio`.

## Iteration 6 – Prompt 4 reliability with local model

- **Issue identified:** Prompt 4 v1.1 was tested 10 times with Ollama `qwen3:4b` on the same verified 30-case input.
- **Original behaviour:** Expected a consistent structured incident report each run.
- **Improvement made:** Added `src/run_reliability_test.py` and `src/summarize_reliability_runs.py`; saved raw responses under `evaluation/reliability_runs/` and results in `evaluation/reliability_testing.csv`.
- **Reason:** Measure whether summaries stay consistent across 10 runs without fabricating results.
- **Result:** Valid JSON was produced 10/10 times, but only 2/10 runs were fully schema-compliant. Six runs returned an input-like schema and two runs omitted PP080 and safety flag PP066. Category counts remained consistent, but report structure did not.
- **Evidence:** `evaluation/reliability_testing.csv`, `evaluation/reliability_testing_summary.md`, `evaluation/reliability_runs/`.
- **Recommended next improvement:** Add a strict Prompt 4 output-schema validation gate and retry/escalate non-compliant runs; test on a stronger model if higher consistency is required.

## Iteration 7 – Prompt 4 v1.2 output contract and reliability retest

- **Issue identified:** Prompt 4 v1.1 reliability testing showed only 2/10 fully schema-compliant reports; 6 runs echoed the input schema and 2 omitted PP080 and safety flag PP066.
- **Original behaviour:** The model could return the input structure (`cause_counts`, `groups`) instead of the required report, and could drop unclassified complaints or safety flags.
- **Improvement made:** Created `prompts/prompt_4_reporting_v1_2.txt` with a strict output contract: report-only top-level keys, all five categories required in `root_cause_summary`, an `unclassified_complaints` array, `safety_incidents_flagged` objects with `complaint_id`, and expanded `validation` fields. Updated `src/run_reliability_test.py` and `src/summarize_reliability_runs.py` for v1.2. Archived v1.1 evidence under `evaluation/reliability_runs_v1_1/`, `evaluation/reliability_testing_v1_1.csv` and `evaluation/reliability_testing_summary_v1_1.md`.
- **Reason:** Eliminate input-schema echoing and omissions of unclassified complaints and safety flags.
- **Result:** All 10 v1.2 runs produced valid JSON in the report structure with identical category counts, PP080 unclassified, all six safety incidents flagged and supervisor approval Pending. Input-schema echoing was eliminated (0/10 vs 6/10). However, only 1/10 runs contained every required key — 9 runs omitted `report_title` and `executive_summary`.
- **Evidence:** `evaluation/reliability_testing.csv`, `evaluation/reliability_testing_summary.md`, `evaluation/reliability_runs/`.
- **Recommended next improvement:** Add a strict Prompt 4 output-schema validation gate that retries or escalates runs missing required keys; test on a stronger model if higher consistency is required.

## Completed Improvement – External tool comparison

- **Issue identified:** ChatGPT and Gemini needed to be tested on the same inputs.
- **Improvement made:** Both tools were run once on the same 30 complaints with Prompt 1 v1.1; outputs saved as `evaluation/chatgpt_prompt1_output.json` and `evaluation/gemini_prompt1_output.json`; results documented in `documentation/ai_tool_comparison.md` with share links.
- **Result:** ChatGPT Free 96.67% accuracy (29/30), Gemini Free 93.33% (28/30); ChatGPT selected as primary tool for this project.
- **Evidence:** `documentation/ai_tool_comparison.md`, `evaluation/chatgpt_prompt1_output.json`, `evaluation/gemini_prompt1_output.json`.
