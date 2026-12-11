# PlastiPro – Problem Canvas
**Case Study No. 135: Incident and Complaint Root-Cause Summariser**

### 1. User
The main users are the Quality Control Team, Safety Team and Supervisors of PlastiPro, a plastic packaging manufacturing company located in Vadodara, Gujarat.

### 2. Input
The system receives synthetic customer complaints and incident notes related to packaging defects. The dataset will contain at least 100 complaints, representing approximately 80 complaints per month.

Examples include:
- Plastic bottles leaking.
- Damaged packaging seals.
- Incorrectly printed labels.
- Cracked plastic containers.
- Defective packaging materials.

### 3. Output
The AI system generates:
- Extracted complaint details such as who, what, when and where.
- Categorised complaints grouped by suspected root cause.
- Number of occurrences for each cause.
- A ranked cause table.
- Structured incident reports.
- Verification status and information requiring supervisor review.

### 4. Pain Point
Currently, complaints and incident notes are written in unstructured text. Employees must manually read each complaint, identify recurring problems, group similar causes, count occurrences and prepare reports. This process takes several hours and may result in inconsistent categorisation or human errors.

### 5. Success Measure
The project will be considered successful when:
- At least 100 synthetic complaints can be processed.
- Similar complaints are correctly grouped by cause.
- Cause counts match the original dataset and pivot-table results.
- At least 30 test cases are evaluated.
- The main prompt is tested 10 times to measure reliability.
- Reports contain evidence from the original complaints.
- Hallucinations and missing information are identified rather than invented.
- Report preparation time and quality improve compared with manual processing.

### 6. Risk
- **Hallucination:** AI may generate causes that are not mentioned in complaints.
- **Incorrect grouping:** Different defects may be placed in the same category.
- **Privacy:** Real employee names or personal information may be exposed.
- **Bias:** AI may incorrectly prioritise certain complaint categories.
- **Safety:** Incorrect conclusions may affect safety-related decisions.

**Risk Control:** Use synthetic data, remove worker names, verify every output against original complaints and require supervisor approval before taking action. AI suggestions will not be treated as confirmed root causes.