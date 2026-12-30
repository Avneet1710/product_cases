**Evaluation, Testing,  
UAT & Success Metrics**

Commercial Property Insurance Quoting Solution

# Purpose

Define how the product will be evaluated, tested and accepted, and how its impact on quote speed, underwriting quality and business outcomes will be measured.

# Executive summary

The solution must improve quotation speed without weakening underwriting controls. The case baseline is a six-day quote turnaround, and 35% of good deals are lost because of slow quoting; faster competitors quote in approximately 24 hours. A successful product must improve speed and preserve risk quality simultaneously.

This framework separates AI/model evaluations, software testing, User Acceptance Testing (UAT), and product/business metrics.

# 1. North Star Metric

**Safe 24-Hour Quote Rate**

Percentage of eligible insurance applications that receive an accurate quote within 24 hours and pass the required underwriting risk controls.

## Formula

**(Eligible applications quoted within 24 hours and passing risk controls ÷ Total eligible applications) × 100**

| **Measure**                         | **Case baseline** | **Provisional target / direction**                       |
|-------------------------------------|-------------------|----------------------------------------------------------|
| Quote turnaround time               | 6 days            | Within 24 hours for eligible applications                |
| Good deals lost due to slow quoting | 35%               | Reduce materially; establish measured post-launch target |
| Safe 24-hour quote rate             | Not provided      | 80% initial planning target                              |

The 80% target is a proposed planning assumption, not a result stated in the case. Define eligibility consistently (for example, once minimum required information is received). Do not exclude difficult submissions merely because the system struggles to process them. A quote should not count as successful if it has a material error or bypasses a mandatory risk referral.

# 2. AI and system evaluations (Evals)

Evaluate each AI capability independently using representative, manually verified test data. Include varied broker layouts, scanned and digital PDFs, spreadsheet variants, incomplete submissions and conflicting values. Maintain a held-out regression set for repeatable comparisons.

## 2.1 Document extraction – US-01

| **Evaluation**            | **Definition**                                                            | **Provisional target**      |
|---------------------------|---------------------------------------------------------------------------|-----------------------------|
| Field extraction accuracy | Correct extracted fields ÷ evaluated fields                               | ≥95%                        |
| Critical field accuracy   | Insured name, address, building value, occupancy and construction details | ≥98%                        |
| Document classification   | Correctly identified document types ÷ evaluated documents                 | ≥95%                        |
| Missing-field detection   | Missing fields correctly identified ÷ actual missing fields               | ≥95%                        |
| Source traceability       | Extracted values linked to source page/location                           | 100% for supported fields   |
| Confidence calibration    | Low-confidence values appropriately flagged                               | Validate by confidence band |

Test extracted address, construction type, building value, occupancy and year built against a manually verified reference. Record field-level errors and preserve the source location for each extracted value.

## 2.2 Spreadsheet standardization – US-02

| **Evaluation**              | **Definition**                                           | **Provisional target** |
|-----------------------------|----------------------------------------------------------|------------------------|
| Column mapping accuracy     | Broker columns mapped to the correct standard fields     | ≥95%                   |
| Data normalization accuracy | Correct handling of units, dates, currencies and formats | ≥98%                   |
| Schema recognition          | Supported layouts correctly recognized and processed     | ≥95%                   |
| Duplicate detection         | Duplicate records correctly identified                   | ≥98%                   |
| Data preservation           | No unintended loss of source information                 | 100%                   |

Test multiple broker templates expressing the same concept with different headers (e.g., Building Value, Property Valuation and Insured Amount). Verify standardized output and preserve the original source.

## 2.3 Claims and risk monitoring – US-08 and US-13

| **Evaluation**                | **Definition**                                        | **Provisional target** |
|-------------------------------|-------------------------------------------------------|------------------------|
| Claims matching accuracy      | Claims associated with the correct property or policy | ≥98%                   |
| Claims retrieval completeness | Relevant available claims retrieved for a property    | ≥95%                   |
| Risk referral recall          | Known high-risk cases correctly flagged               | ≥98%                   |
| Risk referral precision       | Flagged cases that meet referral criteria             | ≥85%                   |
| Mandatory referral compliance | Cases meeting mandatory rules escalated correctly     | 100%                   |

A false negative is a high-risk property incorrectly treated as standard; a false positive is a standard property unnecessarily referred. Prioritize recall for mandatory referral rules while monitoring false positives. Agree thresholds with underwriting and risk stakeholders.

## 2.4 AI underwriting recommendations – US-05

| **Evaluation**             | **What to assess**                                                        |
|----------------------------|---------------------------------------------------------------------------|
| Recommendation consistency | Similar applications receive appropriately consistent recommendations.    |
| Evidence grounding         | Recommendations are supported by actual property and claims information.  |
| Explanation accuracy       | Explanations correctly represent contributing risk factors.               |
| Expert agreement           | Agreement with independent expert underwriter assessments.                |
| Unsupported content        | Frequency of recommendations containing unsupported facts.                |
| Override analysis          | Frequency, reasons and outcomes when underwriters modify recommendations. |

Do not use a low override rate as the sole measure of success. Correct human overrides are an important safety mechanism.

## 2.5 CAT model integration and risk scoring – US-14

- Validate completeness and accuracy of COPE inputs.

- Verify mapping of property and geographic information to the selected CAT model's input requirements.

- Check that displayed outputs match vendor/model outputs and are interpreted correctly.

- Validate risk-score explanations against documented model factors.

- Test handling of unavailable, incomplete or unsupported model inputs.

Do not impose a universal model-accuracy threshold. Validation should follow the selected vendor's documentation, peril coverage, output definitions and approved model benchmarks.

# 3. Functional and non-functional testing

| **Test type**       | **Scope**                                         | **Example**                                           |
|---------------------|---------------------------------------------------|-------------------------------------------------------|
| Unit testing        | Individual functions and components               | PDF extraction, field validation and column mapping   |
| Integration testing | Connections between services and data sources     | Document AI to claims data service                    |
| End-to-end testing  | Complete application journey                      | Submission through review, referral and quote         |
| Regression testing  | Previously working features after changes         | Previously supported broker templates still process   |
| Performance testing | Throughput, concurrency and response times        | Expected daily volume and peak concurrent submissions |
| Security testing    | Authentication, authorization and data protection | Broker cannot access another broker's applications    |

## 3.1 Edge cases to test

- Password-protected, corrupted, scanned or low-quality PDFs.

- Excel files with missing sheets, hidden columns, merged cells or unexpected headers.

- Multiple properties in one submission and duplicate documents.

- Conflicting building values across documents, currencies, units and date formats.

- Missing construction, occupancy, protection or exposure information.

- Duplicate or incorrectly matched claims records.

- High-risk applications with incomplete documentation or mandatory referral triggers.

- Broker resubmits documents; underwriter corrects extracted values; manager rejects or escalates a case.

- Document-processing or claims-data service is unavailable.

## 3.2 Provisional non-functional targets

| **Metric**                          | **Provisional target / requirement**                             |
|-------------------------------------|------------------------------------------------------------------|
| Standard submission processing time | ≤2 minutes, subject to document complexity and volume definition |
| Application workspace loading       | ≤3 seconds under agreed test conditions                          |
| Availability                        | ≥99.5%                                                           |
| Concurrency                         | Load-test against forecast peak concurrent users and submissions |
| Audit logging                       | 100% of defined critical underwriting actions                    |
| Unauthorized data access            | Zero successful unauthorized access in security testing          |

# 4. User Acceptance Testing (UAT)

UAT should be performed by representatives of all four personas using realistic, preferably de-identified, broker submissions. For the absolute MVP, prioritize extraction, spreadsheet standardization, high-risk monitoring and historical claims review.

| **Persona**           | **UAT scenario**                               | **Expected outcome / acceptance evidence**                                        |
|-----------------------|------------------------------------------------|-----------------------------------------------------------------------------------|
| Priya – Underwriter   | Upload PDF and extract property details        | Critical fields are correct and traceable to source pages.                        |
| Priya – Underwriter   | Process different broker spreadsheets          | Fields are standardized without manual restructuring; exceptions are visible.     |
| Priya – Underwriter   | Review historical claims                       | Relevant claims are associated with the correct property and traceable.           |
| Rajesh – Manager      | Review high-risk applications                  | Mandatory referral cases are visible and cannot bypass required approval.         |
| Rajesh – Manager      | Review an application with missing information | Missing information and its status are clearly visible.                           |
| Ananya – Broker       | Submit supported document formats              | Files upload successfully and are associated with the correct application.        |
| Ananya – Broker       | Respond to a missing-document request          | New documents attach to the original application without unnecessary duplication. |
| Vikram – Risk Analyst | Review COPE and claims information             | Property information is consolidated, traceable and correctable.                  |
| Vikram – Risk Analyst | Flag a high-risk property                      | Underwriter receives the flag, reason and supporting evidence.                    |

## 4.1 UAT exit criteria

| **Measure**                       | **Provisional acceptance threshold** |
|-----------------------------------|--------------------------------------|
| Critical UAT scenarios passed     | 100%                                 |
| Overall UAT scenarios passed      | ≥95%                                 |
| Open critical defects             | 0                                    |
| Open high-severity defects        | 0                                    |
| User task completion rate         | ≥90%                                 |
| Underwriting stakeholder sign-off | Required                             |
| Risk stakeholder sign-off         | Required                             |

# 5. Product metrics after launch

## 5.1 Business outcome metrics

| **Metric**                       | **Definition / purpose**                                          | **Direction**      |
|----------------------------------|-------------------------------------------------------------------|--------------------|
| Quote turnaround time            | Time from complete submission to quote issuance                   | Decrease           |
| Safe 24-hour quote rate          | Eligible applications quoted within 24h and passing risk controls | Increase           |
| Good-deal loss rate due to delay | Good opportunities lost because the quote was late                | Decrease           |
| Quote conversion rate            | Issued quotes converted into policies                             | Increase           |
| Risk-adjusted profitability      | Profitability of written business considering claims and exposure | Maintain / improve |

## 5.2 Operational efficiency metrics

| **Metric**                       | **Definition**                                                                            |
|----------------------------------|-------------------------------------------------------------------------------------------|
| Average processing time          | Active time spent processing one application.                                             |
| Manual effort reduction          | Reduction in manual data-entry and document-review effort against baseline.               |
| Applications per underwriter     | Completed applications per underwriter per day, segmented by complexity.                  |
| Rework rate                      | Share of applications requiring repeated processing due to errors or missing information. |
| Document processing success rate | Share of submissions processed successfully without technical failure.                    |

## 5.3 AI quality metrics

| **Metric**                   | **Definition**                                                                                |
|------------------------------|-----------------------------------------------------------------------------------------------|
| Extraction accuracy          | Correctly extracted fields divided by evaluated fields.                                       |
| Column mapping accuracy      | Correctly mapped columns divided by evaluated columns.                                        |
| Critical field error rate    | Incorrect critical fields divided by evaluated critical fields.                               |
| Human correction rate        | Extracted fields corrected by users divided by fields reviewed.                               |
| Risk referral recall         | Actual high-risk cases correctly flagged divided by all actual high-risk cases.               |
| Recommendation override rate | Recommendations overridden divided by recommendations reviewed; analyze reasons and outcomes. |

## 5.4 Risk and governance metrics

| **Metric**                       | **Purpose**                                                              |
|----------------------------------|--------------------------------------------------------------------------|
| Missed high-risk referral rate   | Detect high-risk properties incorrectly treated as standard.             |
| Mandatory referral compliance    | Confirm required approvals and escalation rules are followed.            |
| Material quote correction rate   | Detect significant corrections after quote issuance.                     |
| Risk analyst escalation rate     | Monitor specialist-review demand and trends.                             |
| Audit trail completeness         | Confirm critical decisions and changes are traceable.                    |
| Claims and exposure data quality | Monitor accuracy and completeness of information used in risk decisions. |

## 5.5 User adoption metrics

| **Metric**                                        | **Purpose**                                                     |
|---------------------------------------------------|-----------------------------------------------------------------|
| Weekly active underwriters                        | Measure adoption by underwriting staff.                         |
| Share of applications processed in the new system | Measure workflow penetration.                                   |
| AI suggestion acceptance rate                     | Understand recommendation use alongside overrides and outcomes. |
| User task completion rate                         | Measure whether users can complete intended workflows.          |
| User satisfaction (CSAT)                          | Measure user-perceived usefulness and experience.               |
| Time saved per underwriter                        | Measure reduction in manual processing effort.                  |

# 6. Measurement by delivery stage

| **Stage**                       | **Focus**                                    | **Metrics to emphasize**                                                   | **Success signal**                                                                                  |
|---------------------------------|----------------------------------------------|----------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| Stage 1 – Absolute MVP          | Document intelligence and risk visibility    | Extraction, mapping, claims matching, referral recall                      | Structured information is available with less manual preparation; mandatory risk cases are visible. |
| Stage 2 – Workflow              | Application validation and broker experience | Missing-information detection, submission success, rework, processing time | Fewer incomplete submissions and less back-and-forth.                                               |
| Stage 3 – Risk enhancement      | Recommendations and risk workflow            | Recommendation quality, override reasons, referral compliance, workload    | Decision support improves without weakening risk controls.                                          |
| Stage 4 – Advanced intelligence | CAT integration and management visibility    | COPE input quality, model-output consistency, quote turnaround, conversion | More transparent and risk-informed quoting.                                                         |

# 7. Instrumentation: events and data to capture

Reliable metrics require consistent event capture for every application. Use a stable application ID and timestamps, and record actor, source and outcome where appropriate.

| **Event**            | **Data to capture**                                                                         |
|----------------------|---------------------------------------------------------------------------------------------|
| Application received | Application ID, broker ID, received timestamp, submission channel.                          |
| Document uploaded    | Document ID/type/format, upload timestamp, version and processing status.                   |
| Extraction completed | Processing time, extracted fields, confidence, source location and model/version.           |
| Data corrected       | Original and corrected value, field, user, timestamp and correction reason where available. |
| Validation completed | Missing/conflicting fields, validation outcome and resolution status.                       |
| Claims retrieved     | Matched claims, source, matching status and review outcome.                                 |
| Risk assessed        | Risk flags, referral reasons, rules/model version, reviewer and outcome.                    |
| Manager approval     | Approval/rejection, timestamp, comments and escalation path.                                |
| Quote generated      | Quote timestamp, quote ID, premium, status and material revision history.                   |
| Quote outcome        | Accepted/rejected/expired and reason where available.                                       |

# 8. Continuous evaluation loop

1.  Application submitted: capture broker documents and property data.

2.  AI processes information: classify, extract, map and validate.

3.  Human review and corrections: record underwriter and risk analyst decisions.

4.  Capture evaluation data: store errors, corrections, overrides and outcomes.

5.  Re-evaluate models and workflows: run regression tests, monitor quality and improve the system.

Maintain a versioned evaluation dataset with representative broker templates and edge cases. Review performance by document type, broker/template, field, property segment and model version so aggregate scores do not hide weak segments.

# 9. Executive scorecard

| **Category** | **Primary metric**                 | **Provisional target**              |
|--------------|------------------------------------|-------------------------------------|
| North Star   | Safe 24-hour quote rate            | ≥80%                                |
| Speed        | Quote turnaround time              | ≤24 hours for eligible applications |
| AI quality   | Critical field extraction accuracy | ≥98%                                |
| Data quality | Spreadsheet mapping accuracy       | ≥95%                                |
| Risk         | Mandatory referral compliance      | 100%                                |
| Risk         | High-risk referral recall          | ≥98%                                |
| Productivity | Manual processing time             | Reduce by ≥50%                      |
| Business     | Good-deal loss rate due to delays  | Reduce from 35%                     |

All targets are provisional planning targets, not observed company results. Establish baseline values during discovery/pilot, then approve targets with underwriting, risk, product and engineering stakeholders.


# 11. Recommended operating principle

**We are not measuring how much AI the system uses. We are measuring how much faster the insurer can issue accurate, risk-compliant quotes.**

Use Safe 24-Hour Quote Rate as the North Star. Protect it with guardrails for underwriting accuracy, mandatory high-risk referral compliance, material quote correction rate and risk-adjusted profitability. Use AI quality, operational efficiency and adoption metrics to explain why the outcome is improving—or not.
