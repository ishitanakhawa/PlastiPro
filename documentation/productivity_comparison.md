# PlastiPro – Productivity Measurement Report

## 1. Objective

The objective of this report is to examine how AI assistance supports the complaint analysis process at PlastiPro and compare the AI-assisted workflow with the manual approach.

The comparison focuses on 30 synthetic test complaints and covers information extraction, root-cause grouping, complaint counting, verification and structured incident report generation.

## 2. Methods Compared

### A. Manual Method

Without AI assistance, a person would need to:

1. Read all 30 complaint records.
2. Extract the required complaint information.
3. Identify suspected defect causes.
4. Group complaints into defect categories.
5. Count complaints and verify the results.
6. Prepare the final incident report.

### B. AI-Assisted Method

The PlastiPro AI workflow supports these activities through four prompts:

1. **Prompt 1 – Information Extraction:** Extracts structured complaint information.
2. **Prompt 2 – Root-Cause Grouping:** Groups complaints into defect categories.
3. **Prompt 3 – Counting and Verification:** Counts complaints and checks whether all records are accounted for.
4. **Prompt 4 – Incident Report Generation:** Produces a structured incident report.

Human checking and approval are still required before the outputs can be treated as final.

## 3. Actual Timing Status

The project processed and evaluated 30 synthetic complaints using the AI workflow. However, actual manual and AI-assisted completion times were not recorded.

Therefore, a numerical comparison of completion time cannot be established.

| Measurement | Manual Method | AI-Assisted Method |
|---|---|---|
| Complaints in comparison | 30 | 30 |
| Processing workflow | Manual tasks | Four-prompt workflow |
| Actual completion time | Not recorded | Not recorded |
| Human review time | Not recorded | Not recorded separately |
| Time saved | Not measurable | Not measurable |
| Productivity improvement | Not measured | Not measured |

**Important:** No estimated or assumed timings have been presented as actual experimental results.

### Estimated (Illustrative) Timings – 30 Complaints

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

## 4. Work Completed and Productivity Observations

The project demonstrates that AI can support several complaint-processing activities through structured prompts.

The completed work includes:

- Extraction of information from 30 test complaints.
- Grouping of complaints into defect categories.
- Counting and verification of complaint records.
- Generation of a structured incident report.
- Evaluation of prompt outputs against expected results.

These outputs demonstrate workflow support and structured processing. However, they do not independently prove that the AI method is faster than the manual method.

Complaint PP080 also demonstrates why human review remains important: its description was ambiguous, and the AI workflow flagged it for clarification rather than confidently assigning the expected defect category.

## 5. Quality Comparison (Verified Evaluation Results)

Quality scores below are verified evaluation results and are **separate from the productivity estimates above** — they measure output correctness, not speed.

| Measure | Result | Source |
|---|---:|---|
| Prompt 1 classification accuracy – ChatGPT Free | 96.67% (29/30) | `evaluation/chatgpt_prompt1_output.json` vs `evaluation/answer_key.csv` |
| Prompt 1 classification accuracy – Gemini Free | 93.33% (28/30) | `evaluation/gemini_prompt1_output.json` vs `evaluation/answer_key.csv` |
| Prompt 2 grouping accuracy (internal score) | 99.17% | `evaluation/evaluation_scoring_sheet.xlsx` |
| Prompt 3 counting/verification score | 96.43% | `evaluation/evaluation_scoring_sheet.xlsx` |
| Prompt 4 v1.0 report score | 91/100 | `evaluation/evaluation_scoring_sheet.xlsx` |
| Overall internal project score | 96.44/100 | `evaluation/evaluation_scoring_sheet.xlsx` — internal score only, not an official university mark |

## 6. Proposed Timing Experiment

A future experiment can measure the actual time required by both methods.

Recommended procedure:

1. Use the same 30 complaint records for both methods.
2. Start a timer when manual processing begins.
3. Complete all six manual processing tasks and record the total time.
4. Repeat the equivalent tasks using the PlastiPro AI workflow.
5. Include AI execution, checking, corrections and human review in the AI-assisted total.
6. Record both completion times in minutes.
7. Compare the results only after checking that both methods meet the same accuracy and completeness requirements.

For a fair comparison, use the same person, dataset, task requirements and completion criteria wherever possible. A ready-to-fill timing sheet (manual time, AI-assisted time, quality score, errors, corrections, observations) is provided in `evaluation/productivity_comparison.md`.

## 7. Productivity Calculation

Once actual timings are available, the following formulas can be used.

**Time Saved**

Time Saved = Manual Completion Time − AI-Assisted Completion Time

**Percentage of Time Saved**

Percentage of Time Saved = (Time Saved / Manual Completion Time) × 100

**Productivity Improvement**

Productivity Improvement = ((Manual Completion Time / AI-Assisted Completion Time) − 1) × 100

These calculations should only be performed using actual recorded timings. The AI-assisted time must include human review and corrections.

## 8. Limitations

1. Actual manual completion time was not recorded; the 160/30-minute figures are illustrative estimates only.
2. Actual AI-assisted completion time was not recorded.
3. Human review and correction time was not measured separately.
4. No experimentally verified time-saving percentage can be reported; only the illustrative 81.25% estimate is provided.
5. Productivity improvement has not been experimentally verified.
6. The comparison covers 30 test complaints and does not establish the time performance of the workflow on all 120 complaints.

## 9. Conclusion

The PlastiPro AI workflow demonstrates how structured prompts can support complaint extraction, root-cause grouping, counting, verification and incident report generation.

The project provides evidence of AI-assisted processing and output-quality evaluation, plus an illustrative estimate suggesting a potential time saving of about 81.25% (160 vs 30 minutes for 30 complaints). Because actual completion times were not recorded, this estimate is not experimentally verified and a controlled timing experiment using the same 30 complaints is recommended to confirm it.

**Final Finding:** AI-assisted complaint processing was implemented and evaluated for output quality. An illustrative estimate indicates a possible time saving, but measured productivity improvement remains unverified.