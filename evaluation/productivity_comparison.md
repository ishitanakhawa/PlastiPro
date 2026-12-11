# Productivity Comparison – Manual vs AI-Assisted Workflow

**Purpose:** Compare the manual complaint-handling process with the PlastiPro four-prompt AI workflow.  
**Measurement status:** No stopwatch timings were recorded during the project, so measured times are marked **Not Available**. The table below is a comparison framework; estimates are not presented as measured results.  
**Estimated timings:** An illustrative estimate for 30 complaints is provided in the "Estimated (Illustrative) Timings" section below. These are **ESTIMATED / ILLUSTRATIVE only — not measured or experimentally verified results**.

## Task Comparison

| Task | Manual workflow | AI-assisted workflow | Manual time | AI-assisted time | Time saved | Evidence / notes |
|---|---|---|---:|---:|---:|---|
| Collect and clean complaint records | Receive free-text complaints and enter into spreadsheet. | Synthetic CSV dataset already prepared; same cleaning rules apply. | Not Available | Not Available | Not Available | `data/complaints.csv`, `data/test_cases.csv` |
| Extract complaint details | Read each note and manually record who/what/when/where. | Prompt 1 produces structured JSON for 30 records. | Not Available | Not Available | Not Available | `outputs/prompt1_extracted_records.json` |
| Group by suspected cause | Manually compare similar complaints and assign categories. | Prompt 2 groups complaints and flags unclassified cases. | Not Available | Not Available | Not Available | `outputs/prompt2_grouped_complaints.json` |
| Count and verify | Manual tally and pivot-table check. | Prompt 3 counts categories, percentages and verifies IDs. | Not Available | Not Available | Not Available | `outputs/prompt3_verified_counts.json`, `evaluation/pivot_verification.xlsx` |
| Draft incident report | Write report from verified counts and evidence. | Prompt 4 generates structured JSON report. | Not Available | Not Available | Not Available | `outputs/prompt4_final_incident_report.json` |
| Human review | Supervisor checks manual report. | Supervisor checks AI report, safety flags and ambiguous cases. | Not Available | Not Available | Not Available | `documentation/responsible_ai_review.md` |

## Qualitative Assessment

- The AI workflow is likely to reduce repetitive extraction, grouping and counting effort because those steps are structured and repeatable.
- The final report still requires human review, so time savings depend on how quickly reviewers can verify evidence.
- Ambiguous cases such as PP080 show that AI does not remove the need for investigation.
- No claim of measured time savings is made because timings were not recorded.

## Estimated (Illustrative) Timings – 30 Complaints

**These timings are ESTIMATED / ILLUSTRATIVE. They are not measured or experimentally verified results. Actual processing time may vary with complaint complexity, reviewer speed and tool availability. Human verification of AI outputs is still necessary and is included in the AI-assisted estimate.**

| Activity | Manual Process (est.) | AI-Assisted Process (est.) |
|---|---:|---:|
| Reading complaints | 30 min | 5 min |
| Extracting information | 45 min | 8 min |
| Grouping root causes | 30 min | 5 min |
| Counting and verification | 25 min | 7 min |
| Preparing final report | 30 min | 5 min |
| **Total** | **160 min** | **30 min** |

**Estimated calculations:**

- Estimated time saved = 160 − 30 = **130 minutes**
- Estimated time reduction = (160 − 30) / 160 × 100 = **81.25%**
- Estimated productivity improvement = (160 / 30 − 1) × 100 ≈ **433.3%**

## Quality Comparison (Verified Results)

Quality scores below are verified evaluation results and are **separate from the productivity estimates above** — they measure output correctness, not speed.

| Measure | Result | Source |
|---|---:|---|
| Prompt 1 classification accuracy – ChatGPT Free | 96.67% (29/30) | `evaluation/chatgpt_prompt1_output.json` vs `evaluation/answer_key.csv` |
| Prompt 1 classification accuracy – Gemini Free | 93.33% (28/30) | `evaluation/gemini_prompt1_output.json` vs `evaluation/answer_key.csv` |
| Prompt 2 grouping accuracy (internal score) | 99.17% | `evaluation/evaluation_scoring_sheet.xlsx` |
| Prompt 3 counting/verification score | 96.43% | `evaluation/evaluation_scoring_sheet.xlsx` |
| Prompt 4 v1.0 report score | 91/100 | `evaluation/evaluation_scoring_sheet.xlsx` |
| Overall internal project score | 96.44/100 | `evaluation/evaluation_scoring_sheet.xlsx` — internal score only, not an official university mark |

## Timing Sheet for Measured Pilot

No stopwatch timings were recorded during the project, so all measured-time fields below are left blank for a human to complete. Do not estimate or assume values.

| Run | Method | Manual time (min) | AI-assisted time (min) | Quality score (/100) | Errors found | Reviewer corrections | Observations |
|---|---|---:|---:|---:|---|---|---|
| 1 | Manual | | | | | | |
| 1 | AI-assisted (Prompts 1–4 + review) | | | | | | |
| 2 | Manual | | | | | | |
| 2 | AI-assisted (Prompts 1–4 + review) | | | | | | |

**Partial AI-side timing evidence that already exists:** `evaluation/reliability_testing.csv` records genuine elapsed seconds for 10 Prompt 4 report-generation runs on local `qwen3:4b` (range roughly 42–119 seconds per run, mean ≈ 80 s). These measure only the Prompt 4 stage on 30 cases, not the full manual-vs-AI workflow, and are not a substitute for the timed pilot above.

**Calculations to perform only after timings are entered:**

- Time Saved = Manual Completion Time − AI-Assisted Completion Time
- Percentage of Time Saved = (Time Saved / Manual Completion Time) × 100
- Productivity Improvement = ((Manual Completion Time / AI-Assisted Completion Time) − 1) × 100

## How to Measure Properly

1. Choose a fixed sample, e.g., the same 30 test cases.
2. Time a manual pass: read notes, extract fields, group causes, count with a pivot table and draft a report.
3. Time the AI-assisted pass: run Prompts 1–4, verify outputs and complete the same report.
4. Record start/end times, errors found and reviewer corrections.
5. Compare total elapsed time and report quality using the same rubric.

## Limitations

- No measured before/after timings are available; the 160/30-minute figures are illustrative estimates only.
- The dataset is synthetic and small; real complaint volume may differ.
- AI output quality depends on the tool/model used and prompt version.
- Human review time must be included for a fair comparison; the estimate includes it but actual review effort may differ.

**Status:** Illustrative estimates provided above; measured timings can still be recorded during the viva/demo or a timed pilot using the sheet below.
