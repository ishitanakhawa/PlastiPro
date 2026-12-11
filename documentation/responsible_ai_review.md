# PlastiPro Responsible AI Review

**Scope:** Four-prompt complaint extraction, grouping, counting and incident-report workflow for synthetic PlastiPro quality complaints.  
**Review date:** 2026-12-09  
**Data used:** Synthetic complaint records only (`data/complaints.csv`, `data/test_cases.csv`). No real employee names, customer personal data or confidential records are present.

## 1. Data Privacy

- The project uses synthetic data generated for the case study.
- Complaint records contain department, location, source, quantity and complaint text, but no worker names or personal identifiers.
- The answer key and ground truth are kept separate from AI inputs.
- **Risk remaining:** If real complaints are used later, personal data, customer details or confidential quality records could be exposed to cloud AI tools.
- **Control:** Use synthetic/anonymised data only; remove names and identifiers; avoid pasting real records into public chat tools.

## 2. Hallucination Risks

- AI could invent complaint IDs, counts, dates, locations or root causes.
- The workflow reduces this risk by requiring JSON outputs, evidence fields, ID verification and a validation gate after each stage.
- PP080 shows the safer behaviour: the AI chose `Unclear`/unclassified rather than forcing a category.
- **Remaining risk:** Similar ambiguous real complaints may still be misclassified if reviewers do not check evidence.

## 3. Bias

- Synthetic templates may over-represent certain defect categories.
- AI could prioritise frequent categories or repeated complaint wording.
- The test set contains repeated descriptions, so the AI might treat repeated text as stronger evidence than it is.
- **Control:** Human review for unclassified, safety and repeated-description cases; do not treat AI categories as confirmed root causes.

## 4. Human Oversight

- The workflow is designed as **human-in-the-loop** for final decisions: AI suggests suspected causes and reports, but supervisors approve final actions.
- Safety Incident Notes are explicitly flagged for review.
- Supervisor approval remains `Pending` in the report output.
- **Oversight level chosen:** Human-in-the-loop for safety-related and ambiguous cases; human-on-the-loop for routine report drafting.

## 5. Data Accuracy

- Prompt 3 verifies counts, percentages, missing IDs, duplicate IDs and unexpected IDs.
- The pivot verification workbook compares expected and AI counts using formulas.
- PP080 is a known mismatch: expected Cracking Defect vs AI Unclassified. It is documented rather than hidden.
- Full-dataset check (2026-12-09): all 120 complaints appear exactly once across `outputs/batch_1/`–`outputs/batch_4/`; extraction fields match `data/complaints.csv`; AI categories match `data/ground_truth.csv` for 118/120. PP080 and PP102 share identical ambiguous text and remain unclassified.
- **Known batch-report issue:** `outputs/batch_3/batch_3_incident_report.json` flags PP080 under `safety_incidents_flagged`, but PP080's source is Quality Inspection, not Safety Incident Note. The flag is incorrect and is documented here rather than silently edited; reviewers should disregard it.
- **Remaining risk:** Accuracy on real-world, messier complaints is unverified.

## 6. Transparency

- Prompts are saved as versioned text files.
- Outputs are saved as JSON/CSV/XLSX evidence files.
- The final report states that causes are suspected, not confirmed.
- AI use must be disclosed in the final report; see `documentation/ai_use_disclosure.md`.

## 7. Accountability

- The AI does not approve reports or recommend disciplinary action.
- Supervisors and quality teams remain responsible for investigation and corrective action.
- Recommendations must be checked against original complaint evidence before use.

## 8. Risks of Incorrect Quality Incident Classification

- Misclassifying sealing, labelling, cracking, material or packaging-damage complaints could send investigators to the wrong process area.
- Safety-related incidents could be delayed if flagged incorrectly or dismissed.
- Incorrect counts could distort management reporting.
- **Mitigation:** Validation gates, pivot-table cross-check, human review for uncertain/safety cases and supervisor approval before action.

## 9. Go / No-Go Recommendation

**Recommendation: Conditional Go**

The workflow is suitable for a supervised pilot on synthetic or anonymised data because it has validation gates, evidence requirements, ID checks and mandatory human review.

It should **not** be used as an unsupervised production system until:

- Prompt 4 outputs pass a strict schema-validation gate on every run.
- The tool comparison is completed on the same test inputs.
- Real-data privacy controls are confirmed.
- Supervisors validate the PP080-style ambiguous cases and safety flags.

Reliability testing with local Ollama `qwen3:4b` showed that Prompt 4 v1.1 produced stable category counts but inconsistent report structure (2/10 fully schema-compliant; 6/10 echoed the input schema). Prompt 4 v1.2 improved this: all 10 runs produced report-shaped output with correct counts, PP080 unclassified, all six safety incidents flagged and supervisor approval Pending; however only 1/10 run contained every required key (`report_title` and `executive_summary` were omitted in 9 runs). This reinforces the need for mandatory output validation and human review.
