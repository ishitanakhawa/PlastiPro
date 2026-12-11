# PlastiPro Prompt Library Guide

**Purpose:** This guide documents the four-prompt workflow, the reusable prompt templates, the JSON contracts between stages, sample inputs/outputs, version history and the improvement iterations used in the project.

## 1. Prompt Inventory

| Prompt | File | Version | Purpose |
|---|---|---:|---|
| Complaint Information Extraction | `prompts/prompt_1_extraction.txt` | 1.0 | Extract structured complaint details from unstructured text. |
| Complaint Information Extraction | `prompts/prompt_1_extraction_v1_1.txt` | 1.1 | Same as v1.0 plus clearer handling of generic reporter labels and ambiguous evidence. |
| Root-Cause Grouping | `prompts/prompt_2_grouping.txt` | 1.0 | Group complaints into suspected defect categories. |
| Complaint Counting and Verification | `prompts/prompt_3_counting.txt` | 1.0 | Count complaints, percentages and verify IDs. |
| Structured Incident Report Generation | `prompts/prompt_4_reporting.txt` | 1.0 | Generate the management incident report. |
| Structured Incident Report Generation | `prompts/prompt_4_reporting_v1_1.txt` | 1.1 | Same as v1.0 plus `company_name` and `report_generation_date` in the required JSON output. |
| Structured Incident Report Generation | `prompts/prompt_4_reporting_v1_2.txt` | 1.2 | Same as v1.1 plus a strict output contract: report-only keys, all five categories in `root_cause_summary`, `unclassified_complaints` and per-incident `safety_incidents_flagged` objects. |

## 2. Common Prompt Structure

Every prompt follows the same six-part structure:

1. **Role** – the AI acts as a quality-control or reporting specialist.
2. **Context** – explains PlastiPro, the complaint dataset and the previous stage.
3. **Task** – lists exactly what the AI must produce.
4. **Constraints** – includes negative constraints such as "Do not invent…".
5. **Example** – shows a small input/output pair.
6. **Output Format** – requires valid JSON only.

## 3. Interface Contracts

| Stage | Input contract | Output contract | Validation gate |
|---|---|---|---|
| Prompt 1 | One or more raw complaint records with `complaint_id`, `date`, `source`, `department`, `location`, `quantity_affected`, `complaint_text`. | JSON array/object with `complaint_id`, `who`, `what`, `when`, `where`, `department`, `source`, `product`, `quantity_affected`, `suspected_cause`, `cause_status`, `evidence`, `missing_information`, `verification_required`. | Check that every input ID appears once, required fields exist, and `suspected_cause` is one of the five categories or `Unclear`. |
| Prompt 2 | Prompt 1 extracted records. | JSON object with `groups`, `unclassified_complaints`, `total_complaints_processed`, `grouping_status`. | Check that every complaint ID appears exactly once across groups and unclassified complaints. |
| Prompt 3 | Original complaint IDs plus Prompt 2 grouped output. | JSON object with `cause_counts`, `unclassified_count`, `original_total`, `grouped_total`, `total_accounted_for`, `missing_ids`, `duplicate_ids`, `verification_status`, `verification_notes`. | Check that category counts match ID lists, percentages use the original total, and `total_accounted_for` equals `original_total`. |
| Prompt 4 | Prompt 1 records, Prompt 2 groups and Prompt 3 verified counts. | JSON object with report overview, executive summary, root-cause summary, key findings, recommended actions, validation, unclassified complaints, safety flags, human review and supervisor approval. | Check that report counts/IDs match Prompt 3, every complaint ID appears exactly once, safety notes are flagged with `complaint_id`, unclassified complaints are listed, and supervisor approval remains `Pending`. |

## 4. Reusable Templates

### Prompt 1 Template

```text
PROMPT NAME: PlastiPro Complaint Information Extraction
VERSION: [VERSION]

1. ROLE
You are an experienced Quality Control Analyst working for PlastiPro.

2. CONTEXT
PlastiPro receives customer complaints, quality inspection records and safety incident notes.

3. TASK
Extract who, what, when, where, department, source, product, quantity, suspected cause, evidence and missing information from:
[COMPLAINT_RECORDS]

Use only these categories when supported: Sealing Defect, Labelling Defect, Cracking Defect, Material Defect, Packaging Damage. Use "Unclear" when evidence is insufficient.

4. CONSTRAINTS
- Do not invent names, dates, locations or quantities.
- Use null for missing information.
- Do not use generic labels such as "Customer" as a person's name.
- If evidence could fit more than one category, choose "Unclear" and describe the ambiguity.
- Return valid JSON only.

5. OUTPUT FORMAT
[JSON_SCHEMA]
```

### Prompt 2 Template

```text
PROMPT NAME: PlastiPro Root-Cause Grouping
VERSION: [VERSION]

1. ROLE
You are a Manufacturing Quality Analyst.

2. CONTEXT
The previous stage extracted structured complaint records.

3. TASK
Group the following extracted complaints into the five predefined categories or mark them unclassified:
[EXTRACTED_RECORDS]

4. CONSTRAINTS
- Preserve every complaint ID exactly once.
- Do not invent root causes.
- Use "Unclear" when evidence is insufficient.
- Return valid JSON only.

5. OUTPUT FORMAT
[JSON_SCHEMA]
```

### Prompt 3 Template

```text
PROMPT NAME: PlastiPro Complaint Counting and Verification
VERSION: [VERSION]

1. ROLE
You are a Senior Quality Data Analyst.

2. CONTEXT
Complaints have been extracted and grouped.

3. TASK
Count and verify the following original records and grouped output:
Original IDs: [ORIGINAL_IDS]
Grouped output: [GROUPED_OUTPUT]

4. CONSTRAINTS
- Count each ID only once.
- Report missing, duplicate and unexpected IDs.
- Do not use the answer key.
- Return valid JSON only.

5. OUTPUT FORMAT
[JSON_SCHEMA]
```

### Prompt 4 Template

```text
PROMPT NAME: PlastiPro Structured Incident Report Generation
VERSION: [VERSION]

1. ROLE
You are a Senior Quality Assurance Reporting Specialist.

2. CONTEXT
Extraction, grouping and counting are complete.

3. TASK
Generate a structured incident report for:
Extracted records: [EXTRACTED_RECORDS]
Grouped output: [GROUPED_OUTPUT]
Verified counts: [VERIFIED_COUNTS]
Report generation date: [REPORT_DATE]

4. CONSTRAINTS
- Use only supplied verified information.
- Do not present suspected causes as confirmed root causes.
- Flag safety-related complaints for human review.
- Keep supervisor approval Pending.
- Return valid JSON only.

5. OUTPUT FORMAT
[JSON_SCHEMA]
```

## 5. Sample Input and Output

### Prompt 1 sample input

```text
Complaint ID: PP001
Date: 2026-10-18
Source: Quality Inspection
Department: Quality Control
Location: Packaging Unit
Quantity affected: 99
Complaint text: Customer reported that bottles are leaking because the caps were not sealed properly.
```

### Prompt 1 sample output

```json
{
  "complaint_id": "PP001",
  "who": null,
  "what": "Bottles are leaking",
  "when": "2026-10-18",
  "where": "Packaging Unit",
  "department": "Quality Control",
  "source": "Quality Inspection",
  "product": "Bottles",
  "quantity_affected": 99,
  "suspected_cause": "Sealing Defect",
  "cause_status": "Suspected",
  "evidence": "Caps were not sealed properly",
  "missing_information": ["Who reported the complaint"],
  "verification_required": true
}
```

### Prompt 2 sample output pattern

```json
{
  "groups": [
    {
      "group_id": "G001",
      "cause_category": "Sealing Defect",
      "complaint_ids": ["PP001"],
      "complaint_count": 1,
      "common_defect": "Improper packaging seal",
      "evidence": ["Caps were not sealed properly"],
      "confidence": "High"
    }
  ],
  "unclassified_complaints": [],
  "total_complaints_processed": 1,
  "grouping_status": "Completed"
}
```

## 6. Missing-Information Handling

- Reporter names are not present in the synthetic dataset, so `who` is `null`.
- Missing reporter information is recorded in `missing_information`.
- Ambiguous cause evidence uses `Unclear` or `unclassified_complaints` rather than forcing a category.
- Safety Incident Notes are flagged for human review in Prompt 4.

## 7. Validation Instructions

- Prompt 1: every input ID must appear once; required JSON fields must exist; cause must be one of five categories or `Unclear`.
- Prompt 2: every complaint ID must appear exactly once across groups and unclassified complaints.
- Prompt 3: category counts must match ID lists; percentages must use the original total; missing/duplicate/unexpected IDs must be reported.
- Prompt 4: report counts and IDs must match Prompt 3; safety incidents must be flagged; supervisor approval must remain `Pending`.

## 8. Version History

| Version | Date | Change | Reason | Evidence |
|---|---|---|---|---|
| Prompt 1 v1.0 | 2026-12-04 | Initial extraction prompt. | First working version. | `prompts/prompt_1_extraction.txt` |
| Prompt 1 v1.1 | 2026-12-09 | Added explicit rules for generic reporter labels and ambiguous evidence. | Earlier evaluation observed reporter/missing-info issues; PP080 showed ambiguous breakage should stay `Unclear`. | `evaluation/prompt1_evaluation.txt`, `evaluation/pp080_case_analysis.md` |
| Prompt 2 v1.0 | 2026-12-04 | Initial grouping prompt. | First working version. | `prompts/prompt_2_grouping.txt` |
| Prompt 3 v1.0 | 2026-12-04 | Initial counting/verification prompt. | First working version. | `prompts/prompt_3_counting.txt` |
| Prompt 4 v1.0 | 2026-12-04 | Initial report prompt. | First working version. | `prompts/prompt_4_reporting.txt` |
| Prompt 4 v1.1 | 2026-12-09 | Added `company_name` and `report_generation_date` to required JSON output and clarified report date handling. | Evaluation found company/date missing or null in report output. | `evaluation/prompt4_evaluation.txt`, `outputs/prompt4_final_incident_report.json` |
| Prompt 4 v1.2 | 2026-12-09 | Added strict output contract: report-only top-level keys, all five categories required in `root_cause_summary`, `unclassified_complaints` array, `safety_incidents_flagged` objects with `complaint_id`, expanded `validation` fields. | v1.1 reliability retest showed only 2/10 runs schema-compliant; v1.2 aims to prevent input-schema echoing and omissions. | `evaluation/reliability_testing.csv`, `evaluation/reliability_testing_summary.md`, `evaluation/reliability_runs_v1_1/` |

## 9. Improvement Iterations

### Iteration 1 – Prompt 1 missing-information handling

- **Issue identified:** Earlier 10-case evaluation found PP032 used "Customer" as the reporter and PP014 treated a populated location as missing.
- **Original behaviour:** Reporter/missing fields could be handled inconsistently.
- **Improvement made:** Prompt 1 v1.1 explicitly says not to use generic labels such as "Customer" as a name and to keep missing information in `missing_information`.
- **Reason:** Prevent invented or misleading reporter details.
- **Result:** The 30-case Prompt 1 output uses `who: null` and records missing reporter information for all records.
- **Evidence:** `outputs/prompt1_extracted_records.json`, `evaluation/prompt1_evaluation.txt`.

### Iteration 2 – Prompt 4 report metadata

- **Issue identified:** Prompt 4 evaluation found company name and report generation date were requested but missing/null in the output structure.
- **Original behaviour:** `report_generation_date` was `null` in the original JSON copy.
- **Improvement made:** Prompt 4 v1.1 adds `company_name` and `report_generation_date` to the required output format and instructs the model to use the actual generation date.
- **Reason:** Make the final report self-contained and auditable.
- **Result:** `outputs/prompt4_final_incident_report.json` now includes `report_generation_date: "2026-12-09"`; the original `.md` file is preserved unchanged.
- **Evidence:** `evaluation/prompt4_evaluation.txt`, `outputs/prompt4_final_incident_report.json`.

### Iteration 3 – Ambiguous complaint handling

- **Issue identified:** PP080 says only "Some containers broke during normal handling" and could fit Cracking, Material or Packaging Damage.
- **Original behaviour:** Prompt 1/2 could be pressured to match the answer key.
- **Improvement made:** Prompt 1 v1.1 explicitly chooses `Unclear` when evidence could fit more than one category and describes the ambiguity in `missing_information`; Prompt 2 already supports `unclassified_complaints`.
- **Reason:** Avoid forcing unsupported classifications.
- **Result:** PP080 remains unclassified and is marked for human review; counts still total 30.
- **Evidence:** `evaluation/pp080_case_analysis.md`, `outputs/prompt2_grouped_complaints.json`, `outputs/prompt3_verified_counts.json`.

### Iteration 7 – Prompt 4 v1.2 output contract

- **Issue identified:** Prompt 4 v1.1 reliability retest showed only 2/10 fully schema-compliant reports; 6 runs echoed the input schema and 2 omitted PP080 and safety flag PP066.
- **Original behaviour:** The model could return the input structure instead of the report and could drop unclassified complaints or safety flags.
- **Improvement made:** Prompt 4 v1.2 adds a strict output contract — report-only top-level keys, all five categories in `root_cause_summary`, `unclassified_complaints` array, `safety_incidents_flagged` objects with `complaint_id`, and expanded `validation` fields.
- **Reason:** Prevent input-schema echoing and omissions of unclassified complaints and safety flags.
- **Result:** All 10 v1.2 runs produced report-shaped output with stable counts, PP080 unclassified, all six safety incidents flagged and approval Pending; input-schema echoing was eliminated. Only 1/10 run contained every required key (9 runs omitted `report_title` and `executive_summary`), so strict validation is still required.
- **Evidence:** `evaluation/reliability_testing.csv`, `evaluation/reliability_testing_summary.md`, `evaluation/reliability_runs/`, `evaluation/reliability_runs_v1_1/`.
