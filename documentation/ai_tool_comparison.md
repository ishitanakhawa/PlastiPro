# ChatGPT vs Gemini – Practical AI Tool Comparison

**Project:** PlastiPro – Incident and Complaint Root-Cause Summariser  
**Comparison Date:** 9 December 2026  
**Tools Compared:** ChatGPT Free and Gemini Free  
**Prompt Used:** PlastiPro Complaint Information Extraction Prompt v1.1

## 1. Objective

The objective of this comparison was to evaluate ChatGPT Free and Gemini Free on the same PlastiPro complaint information extraction task and determine which tool performed better at identifying suspected complaint causes from unstructured complaint descriptions.

Both tools were tested using the same dataset, prompt and output requirements to maintain a fair comparison.

In addition to practical classification accuracy, the comparison considers usage limits, context window, response speed, cost, privacy and integration capabilities.

## 2. Test Methodology

The following testing procedure was used:

- **Dataset:** PlastiPro test dataset containing 30 complaints.
- **Prompt:** PlastiPro Complaint Information Extraction Prompt v1.1.
- **AI tools tested:** ChatGPT Free and Gemini Free.
- **Test cases:** The same 30 complaints were supplied to both tools.
- **Output format:** One JSON array containing 30 structured complaint records.
- **Evaluation method:** AI-predicted causes were compared against the expected causes in the answer key.

Both AI tools received the following instructions:

1. Process all 30 complaints independently.
2. Preserve every original complaint ID.
3. Use the supplied date, source, department, location and quantity exactly as provided.
4. Do not invent missing information.
5. Follow the specified JSON output schema.
6. Do not skip any complaint.
7. Return valid JSON only.

The answer key was not provided to either AI tool. It was used separately to evaluate their outputs.

Each tool was tested once using the same 30 complaints. Therefore, the results represent a single-run practical comparison rather than a repeated performance benchmark.

## 3. Practical Classification Results

The expected dataset contained six complaints in each of the five defect categories.

| Defect Category | Expected | ChatGPT | Gemini |
|---|---:|---:|---:|
| Sealing Defect | 6 | 6 | 6 |
| Material Defect | 6 | 6 | 5 |
| Packaging Damage | 6 | 6 | 6 |
| Labelling Defect | 6 | 6 | 6 |
| Cracking Defect | 6 | 5 | 5 |
| Unclear / Unclassified | 0 | 1 | 2 |

The additional Unclear / Unclassified predictions were caused by complaints that the tools considered ambiguous.

## 4. Accuracy Comparison

Accuracy was calculated using the number of correctly predicted suspected causes divided by the total number of test complaints.

**Formula:**

Accuracy = (Correct Predictions / Total Test Cases) × 100

| Metric | ChatGPT | Gemini |
|---|---:|---:|
| Total complaints | 30 | 30 |
| Correct predictions | 29 | 28 |
| Incorrect predictions | 1 | 2 |
| Accuracy | 96.67% | 93.33% |

### Result

- ChatGPT achieved 96.67% classification accuracy.
- Gemini achieved 93.33% classification accuracy.
- ChatGPT performed better by 3.34 percentage points in this test.

These figures measure suspected-cause classification only. They do not represent complete field-by-field extraction accuracy.

## 5. Important Case Analysis

### 5.1 PP080 – Cracking Defect

- Expected cause: Cracking Defect.
- ChatGPT prediction: Unclear / Unclassified.
- Gemini prediction: Unclear / Unclassified.

Both tools treated this complaint as ambiguous and did not assign a definite defect category.

Although this does not match the answer key, flagging the complaint for human review avoids making an unsupported classification.

This case demonstrates why human verification is important when complaint descriptions do not provide sufficient evidence.

### 5.2 PP104 – Material Defect

- Expected cause: Material Defect.
- ChatGPT prediction: Material Defect.
- Gemini prediction: Unclear / Unclassified.

ChatGPT matched the expected category, whereas Gemini marked the complaint as unclear.

This difference contributed to the accuracy gap between the two tools.

## 6. Additional Observations

### 6.1 ChatGPT

- Correctly classified 29 out of 30 complaints.
- Preserved all 30 complaint IDs.
- Followed the requested JSON structure.
- Correctly identified the expected category for PP104.
- Marked PP080 as unclear rather than making a definite classification.

### 6.2 Gemini

- Correctly classified 28 out of 30 complaints.
- Preserved all 30 complaint IDs.
- Followed the requested JSON structure.
- Marked both PP080 and PP104 as unclear.
- Used some different product descriptions and wording compared with ChatGPT.

### 6.3 Common Observations

- Both tools processed all 30 complaints.
- Both preserved the original complaint IDs.
- Both handled missing reporter information using null values.
- Both showed caution when complaint descriptions were ambiguous.
- Some product descriptions and extracted wording differed between the two outputs.

The comparison indicates that both tools can support complaint extraction, but their outputs require verification against the original complaint records.

## 7. Free-Tier Feature and Capability Comparison

The following comparison is based on official product documentation available on 9 December 2026. Free-tier limits, model availability and features can change. The exact limits displayed in an individual account may vary.

| Comparison Factor | ChatGPT Free | Gemini Free |
|---|---|---|
| Usage limits | Everyday text chats are listed as unlimited subject to safeguards. File uploads, data analysis and other tools have separate limits. | Standard usage limits apply. The number of prompts and access to some features may be capped and can change based on availability and demand. |
| Context window | The published pricing information lists a 27K total context window for the Free-tier Instant model. Available context can vary by model and feature. | The published context window for users without a Google AI plan is 32K tokens. |
| Speed | Response speed depends on model availability, system load and bandwidth. No stopwatch-based speed comparison was conducted in this project. | Gemini offers Flash models designed for efficient and fast responses. Actual speed depends on the model, prompt and service availability. No stopwatch-based speed comparison was conducted in this project. |
| Cost | Free plan available at no monthly subscription cost. Paid plans provide higher access and additional features. | Free access available without a Google AI subscription. Paid Google AI plans provide higher usage limits and additional capabilities. |
| Privacy | Personal-account users can turn off "Improve the model for everyone" in Data Controls. New conversations are then excluded from model improvement. | Users can manage Gemini Apps Activity and related privacy settings. Google states that a subset of chats may be reviewed by human reviewers to improve services. Temporary chats are available with different data-use conditions. |
| Integration | Supports file uploads, data analysis, web search and other built-in ChatGPT capabilities, subject to Free-tier limits. | Supports Google Workspace-connected services such as Gmail, Drive, Docs, Calendar, Tasks and Keep, subject to account eligibility and settings. |

### 7.1 Usage Limits

ChatGPT Free provides everyday text chat access, subject to safeguards. However, file uploads, data analysis, image generation and other tools have separate limits.

Gemini Free provides standard usage limits. Google does not guarantee a fixed number of prompts for every user, and limits may change depending on model availability, demand and feature usage.

**Finding:** Both tools are suitable for small-scale testing, but large batch processing may require dividing the dataset into smaller batches.

### 7.2 Context Window

A context window determines how much information an AI model can consider together while generating a response.

- ChatGPT Free: Published Instant-model context window of 27K tokens.
- Gemini Free: Published context window of 32K tokens without a Google AI plan.

These values are product-published figures, not a guarantee that every token can be used for complaint data. Instructions, conversation history and output also consume context.

**Finding:** Gemini has a larger published context window in this comparison, but both tools can process the 30-case dataset in smaller batches when required.

### 7.3 Speed

No formal stopwatch-based speed experiment was conducted during the ChatGPT vs Gemini classification test.

ChatGPT response times can depend on bandwidth and availability. Gemini's Flash models are designed for efficient responses.

**Finding:** It would be incorrect to declare one tool faster based on this project's evidence. A separate timed experiment would be needed for a reliable speed comparison.

### 7.4 Cost

Both tools were used through their Free-tier access for the practical comparison.

- ChatGPT Free: No monthly subscription fee.
- Gemini Free: No Google AI subscription required for standard free access.

Both services offer paid plans with higher limits or additional features.

**Finding:** Both tools were suitable for this student project without requiring a paid subscription.

### 7.5 Privacy

Privacy is important because complaint records may contain confidential business information.

ChatGPT provides a Data Controls setting that allows personal-account users to turn off model improvement for new conversations.

Gemini provides Gemini Apps Activity and other privacy controls. Google's privacy documentation explains that a subset of chats may be reviewed by human reviewers to improve services. Users should avoid entering confidential information they would not want reviewed.

For this project, all complaint records are synthetic. No real customer information, passwords, API keys or confidential business records were used.

**Finding:** Both services provide privacy controls, but neither consumer Free tier should automatically be treated as an approved environment for confidential company records. Synthetic or anonymised data should be used for testing.

### 7.6 Integration

ChatGPT provides built-in capabilities such as file uploads, data analysis and web search, subject to plan limits.

Gemini can connect with supported Google Workspace services, including Gmail, Drive, Docs, Calendar, Tasks and Keep, depending on account eligibility and settings.

**Finding:** Gemini has useful integration with Google's ecosystem, while ChatGPT provides convenient built-in file analysis and data-processing capabilities. These capabilities do not mean that every external workflow or spreadsheet integration is automatically configured.

## 8. Limitations of the Comparison

1. The comparison used only 30 test complaints.
2. Each tool was evaluated using one run of the same prompt.
3. Results may change with different prompts, model versions or repeated runs.
4. PP080 is an ambiguous case, so its strict answer-key score does not fully represent the reasoning behind the human-review decision.
5. The comparison focuses primarily on suspected-cause classification, not every field in the extracted records.
6. No formal stopwatch-based speed benchmark was conducted.
7. Free-tier usage limits and model availability can change over time.
8. Published context-window values may not represent the amount of context available for actual complaint records and generated outputs.
9. The results should not be generalised to all complaint types, business environments or datasets.
10. Only Prompt 1 (information extraction) was tested through ChatGPT Free and Gemini Free. Prompts 2 (grouping), 3 (counting/verification) and 4 (report generation) were not run through those tools in this project, so no comparison claims are made for them. Extending the comparison would require access to both free-tier tools and is left as future work.

## 9. Final Tool Selection and Justification

Based on the practical test, **ChatGPT Free was selected as the primary tool for the PlastiPro prompt-engineering workflow.**

The selection was based on the following reasons:

1. **Higher observed accuracy:** ChatGPT achieved 96.67% accuracy, compared with Gemini's 93.33%.
2. **Better result on PP104:** ChatGPT correctly identified Material Defect, whereas Gemini marked the complaint as unclear.
3. **Structured output:** ChatGPT produced the required 30-record JSON output and preserved the complaint IDs.
4. **Workflow suitability:** ChatGPT's file-upload and data-analysis capabilities are useful for working with structured complaint datasets, subject to Free-tier limits.
5. **Cost:** The practical test was completed using free access, without requiring a paid subscription.

Gemini remains a useful alternative, particularly for users who work with Google Workspace services and need its connected-app capabilities.

The selection does not mean ChatGPT is universally more accurate or faster than Gemini. It means ChatGPT performed better on the specific 30-complaint test used in this project.

All AI-generated classifications and reports must still be checked against the source records. Ambiguous complaints and safety-related incidents must be escalated for human review.

## 10. Final Conclusion

The practical comparison showed that ChatGPT achieved a higher suspected-cause classification accuracy than Gemini on the selected PlastiPro test dataset.

| AI Tool | Accuracy | Correct Predictions |
|---|---:|---:|
| ChatGPT Free | 96.67% | 29/30 |
| Gemini Free | 93.33% | 28/30 |

ChatGPT performed better by 3.34 percentage points in this test.

Both tools preserved the original complaint IDs and produced structured outputs. However, both identified PP080 as ambiguous, demonstrating that AI should not replace human judgement when the available evidence is insufficient.

**Final Finding:** ChatGPT Free was selected as the primary tool because it achieved the higher observed classification accuracy and was suitable for the project's structured complaint-processing workflow. This decision is limited to the tested dataset and one run per tool.

## 11. Testing Evidence and Links

1. **Gemini practical test:** https://share.gemini.google/8C5NbtJL4q4S
2. **ChatGPT practical test:** https://chatgpt.com/share/6b19504b-4630-83ee-aefb-1c11852f4821

These links provide supporting evidence of the practical comparison. Access to shared conversations may depend on link availability and sharing permissions.

## 12. Official References

The following official documentation was consulted for the Free-tier feature comparison. Product details and limits were checked on 9 December 2026.

1. **OpenAI – ChatGPT Free Tier FAQ:**  
   https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq

2. **OpenAI – ChatGPT Plans and Pricing:**  
   https://chatgpt.com/pricing/

3. **OpenAI – Data Controls in ChatGPT:**  
   https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt

4. **OpenAI – How OpenAI Handles Data in Consumer Services:**  
   https://help.openai.com/en/articles/7039943-how-openai-handles-data-in-consumer-services

5. **Google – Gemini Apps Limits and Feature Availability:**  
   https://support.google.com/gemini/answer/16275805

6. **Google – Gemini Apps Privacy Hub:**  
   https://support.google.com/gemini/answer/13594961

7. **Google – Connect Google Workspace to Gemini Apps:**  
   https://support.google.com/gemini/answer/15229592

**Note:** Official product documentation describes available features and policies. The accuracy figures in this report come from the project's own practical test, not from the vendors' documentation.