# AI Use Disclosure

**Project:** PlastiPro – Incident and Complaint Root-Cause Summariser  
**Disclosure date:** 2026-12-09

## AI Tools Used

| Tool / assistant | Where used | What it helped with | What was checked manually |
|---|---|---|---|
| Devin (Cognition) | Completion tasks | Audited files, created evaluation workbooks, documentation, README, final report, batch-output cleanup and reliability scripts; ran the Prompt 4 v1.2 reliability retest via local Ollama. | All generated content was checked against existing CSV/JSON/XLSX evidence; no scores or AI runs were invented. |
| Ollama local model `qwen3:4b` | Reliability testing scripts `src/run_reliability_test.py` / `src/summarize_reliability_runs.py` | Ran genuine local Prompt 4 report-generation tests: 10 runs for v1.1 (archived under `evaluation/reliability_runs_v1_1/`) and 10 runs for v1.2 (`evaluation/reliability_runs/`). | Outputs are parsed and checked for valid JSON, required report keys, complaint IDs, counts and hallucinated IDs. |
| Unknown AI tool | Original Prompt 1–4 outputs in `outputs/` | Generated the existing extraction, grouping, counting and report outputs before this completion task. | The generating tool is **not recorded**, so it is marked **Unverified**. Outputs were checked against `data/test_cases.csv` and `evaluation/answer_key.csv`. |
| ChatGPT Free / Gemini Free | Prompt 1 evaluation comparison | Tested on the same 30 complaints with Prompt 1 v1.1; outputs saved as `evaluation/chatgpt_prompt1_output.json` and `evaluation/gemini_prompt1_output.json`. | Outputs were scored against `evaluation/answer_key.csv`; share links recorded in `documentation/ai_tool_comparison.md`. |

## What AI Did Not Do

- AI did not access real customer or employee data.
- AI did not approve final incident reports.
- AI did not treat suspected causes as confirmed root causes.
- AI did not use `evaluation/answer_key.csv` as an input to the prompts.

## Manual Checks Performed

- Compared Prompt 1 fields against `data/test_cases.csv`.
- Compared Prompt 2 categories against `evaluation/answer_key.csv`.
- Verified Prompt 3 counts, percentages, missing IDs and duplicate IDs.
- Checked Prompt 4 report counts, safety flags and validation fields against Prompt 3 output.
- Investigated PP080 (and PP102, which has identical ambiguous text) as ambiguous cases instead of forcing a match.
- Verified all 120 batch outputs: every complaint ID appears exactly once and extraction fields match `data/complaints.csv`; AI categories checked against `data/ground_truth.csv` (118/120 match, 2 ambiguous unclassified).
- Validated JSON files, CSV files and Excel workbooks.

## Copyright, Licensing and Attribution

- **Dataset:** `data/complaints.csv`, `data/ground_truth.csv`, `data/test_cases.csv`, `data/batches/` and `evaluation/answer_key.csv` are synthetic records generated for this student project (see `src/generate_data.py`, `src/create_test_cases.py`). They contain no real customer, employee or company data and are the student's own work for academic submission.
- **AI-generated content:** Prompt files, workflow diagrams and project documentation were authored by the student; AI tools assisted drafting and evaluation as listed above. AI-generated outputs under `outputs/` and `evaluation/` are treated as draft work product, checked against source data, and are not presented as confirmed root causes or approved reports.
- **Third-party material:** No third-party datasets, code libraries beyond standard open-source packages (pandas, NumPy, Matplotlib, Seaborn, openpyxl) and no copied case-study text are used. Official product documentation cited in `documentation/ai_tool_comparison.md` is referenced for factual comparison only.
- **Licensing:** The project is submitted for academic evaluation only; it is not distributed as a commercial product. Open-source library licences apply to those libraries as published by their respective maintainers.

## Limitations

- The original generating tool for the existing outputs is unknown.
- Reliability results depend on the local model and prompt version used.
- ChatGPT Free and Gemini Free were each tested once on the same 30 complaints for Prompt 1 extraction only; Prompt 2–4 were not run through those tools.
- Human supervisor review is still required before any report is approved.
