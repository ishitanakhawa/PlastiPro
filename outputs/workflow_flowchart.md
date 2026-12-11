# PlastiPro AI Workflow Flowchart

## Workflow Diagram

```mermaid
flowchart TD
    A(["START: Complaint Input"])
    B["PROMPT 1: Complaint Information Extraction"]
    G1{"Validation Gate 1: IDs, required fields and JSON valid?"}
    C["PROMPT 2: Root-Cause Grouping"]
    G2{"Validation Gate 2: Every complaint ID grouped exactly once?"}
    D["PROMPT 3: Counting and Verification"]
    G3{"Validation Gate 3: Counts, percentages and IDs verified?"}
    E["PROMPT 4: Structured Incident Report"]
    H[["HUMAN REVIEW: Quality/Safety Supervisor"]]
    I{"Supervisor Approval"}
    J(["END: Final Quality Incident Report"])
    F["Return to failed stage or request missing evidence"]

    A --> B
    B --> G1
    G1 -->|"PASS"| C
    G1 -->|"FAIL"| F
    F -->|"Correct and recheck"| B
    C --> G2
    G2 -->|"PASS"| D
    G2 -->|"FAIL"| F
    F -->|"Correct grouping"| C
    D --> G3
    G3 -->|"PASS"| E
    G3 -->|"FAIL"| F
    F -->|"Correct counts/IDs"| D
    E --> H
    H --> I
    I -->|"APPROVED"| J
    I -->|"CHANGES REQUESTED"| H

    classDef startend fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef process fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef decision fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef human fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    classDef output fill:#ccfbf1,stroke:#0f766e,color:#134e4a

    class A,J startend
    class B,C,D,E process
    class G1,G2,G3,I decision
    class H human
    class F output
```

## Stage Purposes and Justifications

| Stage | Purpose | Why it is required | Validation / failure handling | Human review needed? |
|---|---|---|---|---|
| Complaint Input | Receives synthetic complaints and incident notes. | Provides the raw evidence for the whole workflow. | Input must contain unique complaint IDs; duplicates or missing IDs are corrected before processing. | No, unless source records are incomplete. |
| Prompt 1 – Information Extraction | Converts unstructured text into structured JSON. | Makes complaint details consistent and machine-readable. | Validation Gate 1 checks IDs, required fields, JSON validity and allowed cause values. If it fails, the record returns to Prompt 1 or is sent for missing evidence. | Yes for ambiguous evidence such as PP080. |
| Prompt 2 – Root-Cause Grouping | Groups similar suspected defects. | Reduces 30 individual complaints into manageable cause categories. | Validation Gate 2 checks that every complaint ID appears exactly once across groups and unclassified complaints. If it fails, grouping is corrected and rechecked. | Yes for unclassified or low-confidence groups. |
| Prompt 3 – Counting and Verification | Counts categories, percentages and verifies IDs. | Prevents counting errors before report generation. | Validation Gate 3 checks counts against ID lists, percentages against the original total, and missing/duplicate/unexpected IDs. If it fails, counts are recalculated before reporting. | Yes when counts cannot be reconciled. |
| Prompt 4 – Structured Incident Report | Produces the management report. | Turns verified data into a readable incident summary. | Report counts, IDs and validation status must match Prompt 3. If validation failed, the report must be marked for review and cannot be finally approved. | Yes, always before supervisor approval. |
| Human Review and Approval | Quality/safety staff check findings and safety flags. | AI output is advisory only; supervisors make final decisions. | Uncertain causes, safety incidents and failed validation require review. Changes requested return to the relevant stage. | Yes, mandatory. |
| Final Output | Approved incident report. | Provides the final quality record. | Only produced after supervisor approval. | No after approval. |

## Ranked Cause Table Stage

After Prompt 3 verification, the verified counts are sorted into `outputs/ranked_cause_table.csv`. Tied categories share the same rank. Unclassified complaints are shown separately so they are not hidden inside a defect category.

## Human-Review Points

- Any complaint marked `Unclear` or `unclassified`.
- Any Safety Incident Note.
- Any failed validation gate.
- Any repeated or identical complaint description that may need source-record checking.
- Final supervisor approval before the report is treated as approved.
