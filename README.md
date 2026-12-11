# PlastiPro – AI-Based Quality Incident and Complaint Root-Cause Summariser

## 1. Project Overview

PlastiPro is an AI and Prompt Engineering project for a synthetic plastic-packaging manufacturing scenario in Vadodara, Gujarat.

The project processes manufacturing quality complaints and incident notes through a four-prompt workflow:

1. Extract structured complaint information.
2. Group similar suspected defect causes.
3. Count and verify complaints, percentages and IDs.
4. Generate a structured incident report for human and supervisor review.

The workflow uses synthetic data only and keeps suspected causes separate from confirmed root causes.

## 2. Project Objectives

- Convert unstructured complaints into structured information.
- Group complaints into five suspected defect categories.
- Count and verify complaints accurately.
- Generate a structured quality incident report.
- Identify records requiring human review.
- Preserve evidence and avoid inventing missing information.
- Provide auditable evaluation evidence for submission.

## 3. Defect Categories

1. Sealing Defect
2. Labelling Defect
3. Cracking Defect
4. Material Defect
5. Packaging Damage

Complaints that cannot be confidently classified are marked `Unclear` or `Unclassified` and sent for human review.

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL for Excel workbooks
- Visual Studio Code
- AI tools and Prompt Engineering
- Draw.io / Mermaid for workflow diagrams
- Ollama local model `qwen3:4b` for reliability testing

## 5. Dataset

- Main dataset: `data/complaints.csv` contains 120 synthetic complaint records.
- Ground truth: `data/ground_truth.csv` contains expected causes for the 120 records.
- Test dataset: `data/test_cases.csv` contains 30 selected complaints.
- Answer key: `evaluation/answer_key.csv` contains expected causes for the 30 test cases.

The answer key is used only for evaluation and is not supplied to the AI prompts.

## 6. Four-Prompt Workflow

### Prompt 1 – Complaint Information Extraction

Extracts complaint details into structured JSON, including who, what, when, where, department, source, product, quantity, suspected cause, evidence and missing information.

Files:

- `prompts/prompt_1_extraction.txt` version 1.0
- `prompts/prompt_1_extraction_v1_1.txt` version 1.1

### Prompt 2 – Root-Cause Grouping

Groups complaints into suspected defect categories and lists unclassified complaints separately.

File:

- `prompts/prompt_2_grouping.txt`

### Prompt 3 – Counting and Verification

Counts complaints and percentages, checks missing/duplicate/unexpected IDs and verifies that all complaint IDs are accounted for.

File:

- `prompts/prompt_3_counting.txt`

### Prompt 4 – Structured Incident Report Generation

Generates a structured incident report using verified information, flags safety incidents and keeps supervisor approval pending.

Files:

- `prompts/prompt_4_reporting.txt` version 1.0
- `prompts/prompt_4_reporting_v1_1.txt` version 1.1
- `prompts/prompt_4_reporting_v1_2.txt` version 1.2

## 7. Project Structure

```text
PlasticPro_Project/
│
├── data/
│   ├── complaints.csv
│   ├── ground_truth.csv
│   ├── test_cases.csv
│   └── batches/                  # batch_1.csv to batch_4.csv (30 complaints each)
│
├── documentation/
│   ├── problem_canvas.md
│   ├── prompt_library_guide.md
│   ├── productivity_comparison.md
│   ├── ai_tool_comparison.md
│   ├── responsible_ai_review.md
│   ├── ai_use_disclosure.md
│   ├── improvement_log.md
│   ├── demo_viva_notes.md
│   ├── final_completion_checklist.md
│   └── PlastiPro_Final_Report.pdf
│
├── evaluation/
│   ├── answer_key.csv
│   ├── chatgpt_prompt1_output.json
│   ├── gemini_prompt1_output.json
│   ├── evaluation_scoring_sheet.xlsx
│   ├── pivot_verification.xlsx
│   ├── pp080_case_analysis.md
│   ├── productivity_comparison.md
│   ├── rubric_score.md
│   ├── reliability_testing.csv
│   ├── reliability_testing_summary.md
│   ├── reliability_testing_v1_1.csv
│   ├── reliability_testing_summary_v1_1.md
│   ├── overall_testing_summary.txt
│   ├── prompt1_evaluation.txt
│   ├── prompt2_evaluation.txt
│   ├── prompt3_evaluation.txt
│   ├── prompt4_evaluation.txt
│   ├── reliability_runs/
│   └── reliability_runs_v1_1/
│
├── outputs/
│   ├── batch_1/ to batch_4/        # per-batch outputs for all 120 complaints
│   ├── complaint_sources.png
│   ├── workflow_flowchart.md
│   ├── workflow_flowchart.drawio
│   ├── workflow_flowchart.drawio.png
│   ├── prompt1_extracted_records.json
│   ├── prompt2_grouped_complaints.json
│   ├── prompt3_verified_counts.json
│   ├── prompt4_final_incident_report.md
│   ├── prompt4_final_incident_report.json
│   └── ranked_cause_table.csv
│
├── prompts/
│   ├── prompt_1_extraction.txt
│   ├── prompt_1_extraction_v1_1.txt
│   ├── prompt_2_grouping.txt
│   ├── prompt_3_counting.txt
│   ├── prompt_4_reporting.txt
│   └── prompt_4_reporting_v1_1.txt
│   └── prompt_4_reporting_v1_2.txt
│
├── src/
│   ├── generate_data.py
│   ├── inspect_data.py
│   ├── create_test_cases.py
│   ├── run_reliability_test.py
│   └── summarize_reliability_runs.py
│
└── README.md
```

## 8. Output Files

- `outputs/prompt1_extracted_records.json` – structured extraction for 30 test complaints.
- `outputs/prompt2_grouped_complaints.json` – grouped suspected causes.
- `outputs/prompt3_verified_counts.json` – verified counts and ID checks.
- `outputs/prompt4_final_incident_report.json` – final structured incident report with report generation date.
- `outputs/prompt4_final_incident_report.md` – original JSON-content file preserved for evidence.
- `outputs/ranked_cause_table.csv` – ranked cause table including Unclassified.
- `evaluation/pivot_verification.xlsx` – formula-based expected-vs-AI count verification for the 30-case test set and for all 120 complaints.
- `evaluation/evaluation_scoring_sheet.xlsx` – completed scoring workbook.
- `outputs/batch_1/` to `outputs/batch_4/` – extraction, grouping, verification and incident-report outputs for all 120 complaints (four batches of 30).

## 9. Evaluation Process

- Prompt 1 fields were checked against `data/test_cases.csv`.
- Prompt 2 categories were checked against `evaluation/answer_key.csv`.
- Prompt 3 counts, percentages and IDs were verified.
- Prompt 4 report counts, safety flags and validation fields were checked against Prompt 3 output.
- PP080 was investigated separately because its complaint text is ambiguous.
- Reliability testing used the local Ollama model `qwen3:4b` for 10 Prompt 4 runs per prompt version. Prompt 4 v1.1 produced stable counts but inconsistent report structure (2/10 fully schema-compliant); Prompt 4 v1.2 produced report-shaped output in all 10 runs with stable counts, PP080 unclassified and all safety flags present, though only 1/10 run contained every required key. See `evaluation/reliability_testing.csv` and `evaluation/reliability_testing_summary.md`.

## 10. Known Issues and Limitations

- PP080 and PP102 are intentionally unclassified because "Some containers broke during normal handling" does not specify whether the issue is cracking, material weakness or packaging damage; both are flagged for human review.
- All 120 complaints were processed in four batches of 30; every complaint ID is accounted for exactly once and extraction fields match `data/complaints.csv`. AI categories match `data/ground_truth.csv` for 118/120 complaints; the two exceptions are the ambiguous PP080 and PP102.
- The original generating tool for the existing outputs is not recorded and is marked Unverified.
- ChatGPT Free and Gemini Free were each tested once on the same 30 complaints with Prompt 1 v1.1 (96.67% vs 93.33% accuracy); Prompt 2–4 were not run through those tools. See `documentation/ai_tool_comparison.md`.
- Prompt 4 reliability with local `qwen3:4b` improved with v1.2 (no input-schema echoing, all complaints and safety flags present in every run) but strict key-level compliance is still inconsistent; output validation is required.
- Measured manual-vs-AI time savings were not recorded; illustrative estimates (160 vs 30 min, ~81.25% estimated reduction) are documented in `evaluation/productivity_comparison.md` and clearly labelled as not measured.
- The official university rubric was not found in the project files; see `evaluation/rubric_score.md`.
- AI outputs require human review and supervisor approval before use.

## 11. Setup Instructions

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required libraries:

```bash
python -m pip install pandas numpy matplotlib seaborn openpyxl
```

Generate the synthetic dataset:

```bash
python src/generate_data.py
```

Inspect the dataset:

```bash
python src/inspect_data.py
```

Create the 30-case test set and answer key:

```bash
python src/create_test_cases.py
```

Run Prompt 4 reliability testing with Ollama (requires Ollama running locally with `qwen3:4b`):

```bash
python src/run_reliability_test.py
```

## 12. Human Review Requirements

- Unclassified or `Unclear` complaints require review.
- Safety Incident Notes require review.
- Failed validation gates require correction before reporting.
- Supervisor approval must remain `Pending` until an authorised supervisor reviews the report.
- AI-suggested causes are not confirmed root causes.

## 13. Conclusion

The PlastiPro project demonstrates a structured prompt-chain workflow for manufacturing quality complaint analysis. The project includes synthetic data, four prompt stages, verified outputs, evaluation evidence, responsible-AI review and documentation for final submission. Human review remains essential before any report is approved.
