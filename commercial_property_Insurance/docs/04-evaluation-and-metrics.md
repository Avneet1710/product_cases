# Evaluation, Testing, UAT & Success Metrics
## Case 01 — Slow Quotes in Commercial Property Insurance

> **Purpose:** Define how the proposed solution will be evaluated, tested, accepted by users, and monitored after release. The framework measures whether the system speeds up quoting while preserving underwriting quality and risk controls.

## 1. Context and measurement principles

The case describes a mid-sized commercial property insurer with 120 underwriters. Underwriters manually review approximately 15–20 broker submissions per day, often containing PDFs, historical claims spreadsheets, and building photographs. The current quote turnaround is six days; faster competitors quote in 24 hours; and the insurer loses 35% of good deals due to slow quoting.

The product must therefore improve two outcomes together:

1. **Speed:** reduce the time required to produce a quote.
2. **Underwriting quality:** avoid incorrect or insufficiently reviewed risk decisions.

A faster process is not successful if it creates material extraction errors, misses mandatory risk referrals, or produces inaccurate quotes. Equally, a highly accurate process is not successful if the quote still takes six days.

### Measurement principles

- Measure the end-to-end workflow, not only model accuracy.
- Separate AI/model evaluation from functional software testing and UAT.
- Establish baselines before setting final targets.
- Segment results by document type, broker, property type, peril, and application complexity where data permits.
- Keep human review and approval for underwriting decisions.
- Treat risk, privacy, security, and auditability as release guardrails.
- Report both averages and distributions (for example, median and 90th percentile turnaround time).

## 2. North Star Metric

### Safe 24-Hour Quote Rate

**Definition:** The percentage of eligible, complete applications that receive a quote within 24 hours and satisfy defined underwriting quality and risk-control requirements.

$$
\[
\text{Safe 24-Hour Quote Rate} =
\frac{\text{Eligible applications quoted within 24 hours and passing risk controls}}
{\text{Total eligible applications}}
\times 100
\]
$$

An application should be considered eligible only after the agreed minimum submission requirements are met. The eligibility definition must be consistent and must not be changed to exclude difficult cases simply because the system cannot process them.

A quote should count as safe only if it:
- has passed required data and underwriting checks;
- has received all mandatory human approvals and referrals;
- has no material error attributable to incorrect extraction, mapping, or risk handling; and
- is traceable to its supporting application information and decisions.

**Provisional target:** 80% of eligible applications. This is a planning hypothesis, not a case-provided baseline. Confirm it after measuring current performance and reviewing application complexity.

### Guardrail metrics

The North Star must be interpreted alongside these guardrails:

| Guardrail | Why it matters |
|---|---|
| Mandatory referral compliance | Required high-risk cases must not bypass review. |
| Material quote correction rate | Speed must not increase incorrect quotes. |
| Critical-field error rate | Incorrect values such as address, occupancy, construction, or building value can affect underwriting. |
| Risk-adjusted profitability / loss performance | Faster quoting must not encourage unprofitable risk selection. |
| Audit-trail completeness | Decisions, corrections, approvals, and overrides must be traceable. |
| Security and privacy incidents | Sensitive broker and insured information must remain protected. |

## 3. AI and system evaluations (Evals)

Evals measure the quality of AI or automated outputs against a human-verified reference dataset. Evaluate each capability independently; do not rely on one overall accuracy score.

### 3.1 US-01 — Document classification and information extraction

**Objective:** Verify that the system correctly identifies document types and extracts relevant insurance information from PDFs, Excel files, and other supported documents.

| Evaluation | Measurement | Provisional target |
|---|---|---:|
| Field extraction accuracy | Correct extracted fields / all evaluated fields | ≥95% |
| Critical-field accuracy | Correct critical fields / all evaluated critical fields | ≥98% |
| Document classification accuracy | Correct document classifications / all evaluated documents | ≥95% |
| Missing-field detection recall | Missing required fields correctly identified / all missing required fields | ≥95% |
| Source traceability | Extracted fields with a valid source reference / all extracted fields | 100% |
| Confidence calibration | Whether confidence scores correspond to observed correctness | Validate by confidence band |

Critical fields should be agreed with underwriting, but may include insured/property identity, address, occupancy, construction, building value, policy dates, and relevant claims details.

**Evaluation method:**
1. Build a representative, permissioned dataset of broker submissions.
2. Have qualified reviewers create ground-truth labels.
3. Include scanned and digital PDFs, different spreadsheet structures, multi-property submissions, and varying document quality.
4. Compare system output with ground truth at field level.
5. Report results by field, document type, broker template, and confidence band.

**Example:**

| Field | Ground truth | System output | Result |
|---|---|---|---|
| Property address | 24 Park Avenue | 24 Park Avenue | Pass |
| Construction type | Masonry | Masonry | Pass |
| Building value | $2,500,000 | $2,500,000 | Pass |
| Occupancy | Warehouse | Retail | Fail |
| Year built | 1998 | 1998 | Pass |

The system should retain the source document and page/sheet/cell reference for extracted values where technically possible.

### 3.2 US-02 — Spreadsheet schema recognition and standardization

**Objective:** Confirm that different broker spreadsheet layouts can be mapped into a consistent internal data structure without silently changing or losing information.

| Evaluation | Measurement | Provisional target |
|---|---|---:|
| Column mapping accuracy | Correct mappings / all evaluated mappings | ≥95% |
| Data normalization accuracy | Correct normalized values / all evaluated values | ≥98% |
| Template recognition accuracy | Correctly recognized supported layouts / all evaluated layouts | ≥95% |
| Duplicate detection precision and recall | Duplicate records correctly identified | Establish baseline |
| Data preservation | Source values retained or traceably transformed | 100% |

Example mappings:

| Broker A | Broker B | Broker C | Standard field |
|---|---|---|---|
| Building Value | Property Valuation | Insured Amount | Building Value |
| Construction | Build Type | Structure | Construction Type |
| Occupancy | Business Use | Property Usage | Occupancy |
| Claim Amount | Loss Value | Paid Loss | Claim Amount |

Test unfamiliar layouts, renamed columns, reordered columns, merged cells, multiple worksheets, different units/currencies, blank cells, duplicate rows, and ambiguous labels. Ambiguous mappings should be flagged for review rather than guessed.

### 3.3 US-08 and US-13 — Claims context and high-risk monitoring

**Objective:** Ensure that relevant claims are associated with the correct property and that applications meeting approved referral criteria are escalated.

| Evaluation | Measurement | Provisional target |
|---|---|---:|
| Claims-to-property match accuracy | Correct matches / all evaluated matches | ≥98% |
| Claims retrieval completeness | Relevant available claims retrieved / relevant claims in source data | ≥95% |
| Mandatory referral recall | Cases meeting mandatory referral rules that are flagged / all cases meeting those rules | 100% |
| Referral precision | Flagged cases that meet referral criteria / all flagged cases | ≥85% |
| Mandatory escalation compliance | Mandatory referral cases routed correctly | 100% |

Targets must be validated against actual data and risk appetite. For mandatory referral rules, recall and compliance are more important than minimizing the number of referrals.

- **False positive:** a case is flagged although it does not meet the agreed referral criteria.
- **False negative:** a case meeting referral criteria is not flagged.

A false negative can expose the insurer to avoidable risk. Additional manual review from false positives is undesirable, but should not be optimized at the expense of mandatory risk controls.

### 3.4 US-05 — AI underwriting recommendations

Evaluate this capability when it is introduced. Recommendations should be assessed separately from extraction quality.

| Evaluation | What to assess |
|---|---|
| Evidence grounding | Whether each recommendation is supported by available application, claims, and property information. |
| Recommendation consistency | Whether materially similar cases receive consistent recommendations under the same rules and context. |
| Explanation accuracy | Whether explanations correctly describe the evidence and factors used. |
| Expert agreement | Agreement between recommendations and qualified underwriter assessments. |
| Unsupported-content rate | Frequency of statements not supported by the source data or approved guidance. |
| Override analysis | Frequency, reasons, and outcomes when underwriters change recommendations. |

Do not use a low override rate as the sole measure of success. An appropriate override is evidence that human review is working.

### 3.5 US-12 and US-14 — COPE and catastrophe model integration

Keep these capabilities distinct:

- **US-12:** capture and consolidate structured COPE information — Construction, Occupancy, Protection, and Exposure.
- **US-14:** incorporate relevant catastrophe model outputs and present explainable risk scores.

COPE is property input information; it is not itself a CAT model output.

Evaluate US-12 for:
- completeness of required COPE fields;
- correctness of extracted or entered values;
- validation of units, categories, and allowed values;
- provenance and traceability of each value; and
- handling of unknown, unavailable, or conflicting information.

Evaluate US-14 for:
- correct mapping of property and geographic inputs to the selected model;
- successful and valid model integration;
- correct interpretation and display of model outputs;
- traceability to model version, input data, and run timestamp;
- consistency of displayed scores with approved model outputs; and
- clear handling of unavailable or unsupported inputs.

Do not assume a universal CAT model accuracy threshold. Validation must follow the selected vendor/model documentation, peril, output type, and the insurer's model governance requirements. Confirm vendor access, licensing, data requirements, and API availability before committing to delivery.

## 4. Functional and non-functional testing

Evals assess output quality. Software testing verifies that the product behaves correctly and reliably.

### 4.1 Testing types

| Test type | Purpose | Example |
|---|---|---|
| Unit testing | Validate individual functions and components | PDF parsing, field validation, spreadsheet mapping |
| Integration testing | Validate service-to-service interactions | Document processing to submission record; claims data retrieval |
| End-to-end testing | Validate the complete business workflow | Submission through review, referral, approval, and quote |
| Regression testing | Ensure changes do not break existing behavior | Previously supported broker templates still process correctly |
| Performance testing | Validate response time and throughput | Concurrent application uploads and processing |
| Security testing | Validate confidentiality and access control | Broker cannot access another broker's submissions |
| Accessibility and usability testing | Ensure users can understand and operate the interface | Keyboard navigation, readable errors, clear confidence indicators |
| Resilience testing | Validate failure handling and recovery | OCR service unavailable; retry without duplicate application creation |

### 4.2 Edge cases and negative tests

**Documents**
- Password-protected or corrupted PDFs.
- Scanned PDFs with poor image quality or rotation.
- Unsupported file types and oversized files.
- Excel files with multiple sheets, merged cells, hidden rows, formulas, or blank columns.
- Multiple properties in one submission.
- Duplicate documents or revised versions.

**Data**
- Conflicting building values across documents.
- Different currency formats, units, and date formats.
- Missing construction, occupancy, protection, or exposure details.
- Duplicate or ambiguous property identifiers.
- Claims that cannot confidently be matched to a property.
- Contradictory claims histories.

**Risk and workflow**
- Application meets a mandatory referral threshold.
- Application has incomplete information but appears low risk.
- High-risk case is incorrectly classified as standard.
- Risk analyst flags a case and underwriter disagrees.
- Manager approval is required but unavailable.
- User corrects an extracted value after the risk assessment has run.
- A service fails part-way through processing and the user retries.

### 4.3 Provisional non-functional targets

| Metric | Initial target / requirement |
|---|---|
| Standard document processing time | ≤2 minutes per standard submission, subject to file-size and complexity definition |
| Workspace load time | ≤3 seconds for agreed standard conditions |
| Availability | ≥99.5%, subject to agreed service hours and measurement method |
| Concurrent users | Load-test to expected peak usage, including a suitable safety margin |
| Critical action audit logging | 100% |
| Unauthorized access | Zero successful unauthorized access |
| Recovery and retry | No silent data loss or duplicate application creation |

These are proposed engineering targets, not facts from the case. Define test environment, workload, percentile, and service window before using them as acceptance criteria.

## 5. User Acceptance Testing (UAT)

UAT confirms that the solution supports real users and business processes. It should involve the four personas and representative, preferably de-identified, broker submissions.

### 5.1 UAT scenarios by persona

| Persona | Scenario | Expected outcome | Acceptance criteria |
|---|---|---|---|
| Priya — Underwriting Analyst | Upload a PDF and extract property details | Relevant information appears in structured fields | Critical fields are accurate and source references are available |
| Priya — Underwriting Analyst | Process different broker spreadsheets | Information is standardized | Supported layouts map correctly; ambiguous mappings are flagged |
| Priya — Underwriting Analyst | Review historical claims | Claims are associated with the correct property | Claims are visible, traceable, and mismatches are flagged |
| Rajesh — Underwriting Manager | Review high-risk applications | High-risk cases are visible for review | Mandatory referrals cannot bypass required approval |
| Rajesh — Underwriting Manager | Review an application with missing information | Missing information is clearly identified | User can see what is missing and the application's current status |
| Ananya — Insurance Broker | Submit supported document formats | Submission is accepted and recorded | Supported formats upload successfully without forcing one spreadsheet template |
| Ananya — Insurance Broker | Respond to a request for missing documents | Additional documents attach to the correct application | No unnecessary duplicate application is created |
| Vikram — Risk Analyst | Review COPE and claims information | Property and claims context is consolidated | Information is traceable and can be corrected or flagged |
| Vikram — Risk Analyst | Flag a high-risk property | Underwriter receives the risk assessment | Referral reason and supporting evidence are available |

For the **Stage 1 MVP**, prioritize:
- Priya's document extraction and spreadsheet standardization scenarios;
- Rajesh's high-risk monitoring scenario; and
- Vikram's historical claims and property information scenario.

Expand UAT coverage as later stages introduce broker workflows, recommendations, COPE, CAT integration, and dashboards.

### 5.2 UAT exit criteria

| UAT measure | Proposed threshold |
|---|---:|
| Critical UAT scenarios passed | 100% |
| Overall UAT scenarios passed | ≥95% |
| Open critical defects | 0 |
| Open high-severity defects | 0 |
| User task completion rate | ≥90% |
| Underwriting stakeholder sign-off | Required |
| Risk stakeholder sign-off | Required |
| Audit and access-control checks | Passed |

A failed critical risk-control scenario should block release even if the overall pass rate is high.

## 6. Product success metrics

Track product outcomes after launch. A model can perform well in offline evaluation while the overall product still fails to reduce delays or improve the user experience.

### 6.1 Business outcome metrics

| Metric | Definition | Desired direction |
|---|---|---|
| Safe 24-hour quote rate | Eligible applications quoted within 24 hours and passing risk controls / eligible applications | Increase |
| Quote turnaround time | Time from complete submission to quote issuance | Decrease |
| Good-deal loss rate due to delay | Good opportunities lost specifically because of slow quoting / good opportunities | Decrease |
| Quote conversion rate | Issued quotes converted into policies / issued quotes | Increase |
| Risk-adjusted profitability | Profitability of written business after accounting for claims and exposure | Maintain or improve |

### 6.2 Operational efficiency metrics

| Metric | Definition | Why it matters |
|---|---|---|
| Active processing time | Time users spend actively processing an application | Measures manual effort |
| Manual data-entry effort | Time or number of fields manually entered or corrected | Measures automation value |
| Applications processed per underwriter | Completed applications per underwriter per defined period | Measures capacity |
| Rework rate | Applications requiring repeated work due to errors or missing information | Measures workflow quality |
| Document processing success rate | Submissions successfully processed / supported submissions attempted | Measures reliability |
| Time awaiting broker information | Time between a request for information and receipt of the response | Identifies external delays |

### 6.3 AI and data quality metrics

| Metric | Definition |
|---|---|
| Extraction accuracy | Correctly extracted fields / evaluated fields |
| Critical-field error rate | Incorrect critical fields / evaluated critical fields |
| Spreadsheet mapping accuracy | Correct mappings / evaluated mappings |
| Human correction rate | Extracted fields corrected by users / fields reviewed |
| Claims matching accuracy | Correct property-claim matches / evaluated matches |
| Risk referral recall | Actual mandatory-referral cases correctly flagged / all actual mandatory-referral cases |
| Recommendation override rate | Recommendations overridden / recommendations reviewed |

### 6.4 Risk and governance metrics

| Metric | What it identifies |
|---|---|
| Missed mandatory referral rate | Cases requiring referral that were not escalated |
| Mandatory referral compliance | Whether required approvals are followed |
| Material quote correction rate | Quotes requiring significant correction after issuance |
| Risk escalation rate | Share of applications referred for specialist review |
| Audit-trail completeness | Whether required decisions and changes are traceable |
| Claims data quality | Completeness, correctness, and matching quality of claims data |
| Risk-adjusted loss performance | Whether faster quoting changes the quality of business written |

### 6.5 User adoption and experience metrics

| Metric | What it measures |
|---|---|
| Weekly active underwriters | Adoption by underwriting staff |
| Share of applications processed in the new system | Workflow adoption |
| User task completion rate | Whether users can complete key tasks |
| Time saved per underwriter | Reduction in manual effort |
| User satisfaction (CSAT) | Satisfaction with the new workflow |
| Broker submission completion rate | Whether brokers successfully complete submissions |
| Broker follow-up volume | Whether status visibility reduces manual chasing |

## 7. Data and event instrumentation

Reliable measurement requires consistent application-level event logging. Use a unique application ID to connect events across the workflow.

| Event | Data to capture |
|---|---|
| Application received | Application ID, broker ID, received timestamp, channel |
| Document uploaded | Document ID, type, format, file size, upload timestamp |
| Extraction completed | Processing duration, fields, confidence, source references, model version |
| Data corrected | Original value, corrected value, user, timestamp, reason where available |
| Validation completed | Missing fields, conflicts, validation status |
| Claims retrieved | Source, matched claims, match status, matching confidence |
| Risk assessed | Risk flags, referral reasons, rules/model version |
| Human review completed | Reviewer, decision, corrections, timestamp |
| Manager approval | Approval/rejection, comments, timestamp |
| Quote generated | Quote timestamp, quote version, status |
| Quote accepted/rejected | Outcome, timestamp, reason where available |
| Application closed | Final status and reason |

### Measurement definitions to agree

- **Start of quote clock:** timestamp when the agreed minimum required information is received.
- **End of quote clock:** timestamp when the quote is issued to the broker, not when internal processing finishes.
- **Business hours vs. calendar hours:** define whether the 24-hour target uses elapsed time or business hours. The case's competitor benchmark should be clarified before comparing.
- **Paused time:** record time awaiting broker information separately; do not silently remove it from reporting.
- **Eligible denominator:** define inclusion and exclusion rules before launch and keep them stable.
- **Quote quality:** define what constitutes a material correction or a risk-control failure with underwriting and compliance stakeholders.

## 8. Continuous evaluation and improvement loop

Evaluation should continue after deployment. User corrections, overrides, and real outcomes can reveal model and workflow weaknesses.

1. **Capture:** Log submissions, extracted fields, confidence, corrections, referrals, approvals, and quote outcomes.
2. **Review:** Sample outputs and investigate errors, especially critical-field errors and missed referrals.
3. **Label:** Have qualified reviewers create or update ground-truth labels.
4. **Evaluate:** Run the evaluation suite against a fixed benchmark dataset and a representative recent sample.
5. **Improve:** Update prompts, mappings, rules, models, or workflow design through controlled changes.
6. **Regression test:** Re-run the benchmark and critical workflow tests before release.
7. **Monitor:** Watch for drift by broker template, document type, property segment, and model version.

Do not automatically train on every user correction. Corrections should be reviewed, labeled, and governed before becoming training or evaluation data.

## 9. Stage-wise measurement plan

| Delivery stage | Main focus | Metrics to monitor | Release success signal |
|---|---|---|---|
| Stage 1 — Absolute MVP | Document intelligence and risk visibility | Extraction accuracy, mapping accuracy, claims matching, mandatory referral recall, processing time | Underwriters can use standardized information with less manual preparation, while risk referrals remain controlled |
| Stage 2 — Application validation and workflow | Central workspace, validation, broker submission and notifications | Validation precision/recall, submission success, rework rate, incomplete-application rate, processing time | Fewer avoidable information gaps and less back-and-forth |
| Stage 3 — Risk assessment enhancement | Recommendations, workload, COPE and risk escalation | Recommendation grounding, override analysis, COPE completeness, referral compliance, workload and turnaround time | Better-supported decisions and effective risk escalation |
| Stage 4 — Advanced intelligence and experience | Dashboard, broker tracking, CAT integration and risk scoring | CAT input quality, output traceability, score consistency, broker tracking adoption, safe 24-hour quote rate | Improved visibility and risk-informed quoting, subject to model and vendor validation |

## 10. Executive scorecard

Keep the executive view focused. Detailed model and workflow metrics should remain available in supporting dashboards.

| Category | Primary metric | Proposed target |
|---|---|---:|
| North Star | Safe 24-hour quote rate | ≥80% |
| Speed | Quote turnaround time | ≤24 hours |
| AI quality | Critical-field extraction accuracy | ≥98% |
| Data quality | Spreadsheet mapping accuracy | ≥95% |
| Risk | Mandatory referral compliance | 100% |
| Risk | Mandatory referral recall | 100% |
| Productivity | Reduction in active manual processing time | ≥50% |
| Business | Good-deal loss rate due to delays | Reduce from 35% |

All targets above are provisional. Establish baselines during discovery and pilot testing, then agree thresholds with underwriting, risk, engineering, and business stakeholders. Do not trade off mandatory risk controls to improve speed.

## 11. Open decisions and case-document alignment

Resolve these points before treating the framework as a delivery contract:

1. **Broker submission scope:** US-09 is marked Must Have in the user-story table (page 5), but appears in Stage 2 rather than the Stage 1 absolute MVP (page 6). Confirm whether MVP intake is through existing email/file intake or whether broker portal submission is required in Stage 1.
2. **Photo analysis:** The technical diagram (page 9) includes a “Tag photos — Visible hazards” capability. The revised US-12 focuses on structured COPE information. Decide whether photo analysis is out of scope, a separate future capability, or an input to a specific validated workflow.
3. **High-risk referral logic:** Confirm whether approved underwriting rules and referral thresholds already exist for US-08. If not, define them with risk stakeholders before implementation.
4. **Claims data:** Confirm source systems, data quality, identifiers, access, and matching approach for US-13.
5. **CAT model:** Confirm provider, licensing, supported perils, input requirements, output definitions, and integration access before committing to US-14.
6. **24-hour benchmark:** Confirm calendar versus business hours and the precise start/end events used to measure turnaround.

## 12. Product success principle

> **We are not measuring how much AI the system uses. We are measuring how much faster the insurer can issue accurate, risk-compliant quotes.**

The North Star is the **Safe 24-Hour Quote Rate**.

Its guardrails are underwriting quality, mandatory risk referral compliance, material quote correction rate, auditability, and risk-adjusted profitability.

Its supporting metrics measure AI extraction quality, operational efficiency, user adoption, and broker experience.

This connects the technology to the four personas, the delivery stages, and the original business problem: moving from a six-day quoting process toward a 24-hour competitive response without taking on unacceptable property risk.

---

*Source basis: Case 01 — Slow Quotes in Commercial Property Insurance, including the personas, user stories, delivery stages, functional diagram, and technical diagram. Proposed targets and evaluation methods are recommendations and should be validated with business, underwriting, risk, and engineering stakeholders.*
