# PRD and decision tracker: faster, safe commercial property quoting

Avneet Singh · Case 01 (practice case)

## 1. Overview and context

We are building a system that reads and organises broker submissions for commercial property insurance, checks them against underwriting rules and helps an underwriter quote sooner.

A mid-sized business insurer has 120 underwriters, each reading 15 to 20 broker requests a day: PDFs, claim spreadsheets and building photos. It loses 35% of good deals to slow quoting. It takes 6 days to quote, while faster rivals take 24 hours. Hiring more people is too expensive, and older software failed because each broker uses a different spreadsheet layout.

The product has to speed up quoting without insuring risky buildings that lose money.

## 2. Goals and success metrics

North star: Safe 24-Hour Quote Rate, with a planning target of 80%. It is eligible applications quoted within 24 hours and passing risk controls, divided by all eligible applications.

- Speed: median time from submission to quote, and time spent in each step.
- Safety: mandatory referral compliance of 100%, missed high-risk referrals, material quote corrections.
- Adoption: share of submissions handled in the workbench, override rate and reasons.
- Business: share of good deals lost to delay, against the 35% starting point.

Baselines are recorded in Stage 0.

## 3. Users and problems

- Priya Sharma, Senior Underwriting Analyst. Needs to assess and quote faster. Loses time extracting, matching and re-entering data from inconsistent files.
- Rajesh Mehta, Underwriting Manager. Needs a productive team without losing quality. Cannot see status, delay reasons or workload.
- Ananya Kapoor, Commercial Insurance Broker. Needs competitive quotes fast. Waits, chases and cannot see what is missing.
- Vikram Singh, Property Risk Analyst. Needs to stop hazardous properties. Reviews photos and reports by hand, outside the main system.

## 4. Functional requirements

The system must:

- FR1 Accept broker files in different formats (US-09).
- FR2 Extract property details and link each value to its source (US-01).
- FR3 Convert broker spreadsheet layouts to one schema and keep the original (US-02).
- FR4 Flag missing or conflicting information and tell the broker (US-04, US-10).
- FR5 Show claims history beside current property data (US-13).
- FR6 Capture construction, occupancy, protection and exposure data (US-12).
- FR7 Flag high-risk properties, share the assessment and require manager review (US-15, US-08).
- FR8 Give underwriters one workspace to review, correct and decide (US-03).
- FR9 Show AI recommendations with reasons, open to override (US-05).
- FR10 Track status, turnaround and workload (US-06, US-07).
- FR11 Let brokers follow their application and quote (US-11).
- FR12 Bring in catastrophe model outputs and explainable risk scores (US-14).

## 5. Non-functional requirements

- Performance: processing within 2 minutes per submission, under an agreed load profile.
- Scale: at least 2,400 submissions a day, the top of the case range.
- Accuracy: meets the targets in section 8.
- Traceability: every value links to its source, and every recommendation, edit and approval is logged.
- Reliability: a failed file or service stays visible and can be handled manually. Availability target to be agreed.
- Security and privacy: role-based access, encryption in storage and transit, agreed data retention and location.
- Maintainability: versioned rules, prompts and models, each replaceable after evals pass.

## 6. UX/UI and user journeys

### Broker

1. Uploads or emails the files.
2. Receives a list of anything missing.
3. Sends the gaps and follows status until the quote arrives.

### Underwriting analyst

1. Opens the queue, sorted by age and risk flag.
2. Reviews extracted values beside the source page and corrects them.
3. Reads claims history, rule results and any recommendation.
4. Refers the file or prepares the quote.

### Risk analyst and manager

1. The risk analyst opens flagged files, records findings and shares them.
2. The manager approves or returns high-risk files and watches delays and workload.

### Screens

- Broker upload and status.
- Underwriting queue.
- Submission workspace with source viewer.
- Risk review queue.
- Manager dashboard.

UX rules: show why something is flagged, mark low-confidence values clearly, and keep override to one step with a reason.

## 7. Data and analytics

### Data needed

- Broker submissions and attachments.
- Claims history and existing policy records.
- Underwriting rules and guidelines.
- Manually verified labels for testing.

### Events to track

- Submission received, processed and failed.
- Value extracted, corrected and confirmed.
- Missing information requested and received.
- Referral raised, reviewed and closed.
- Recommendation shown, accepted and overridden.
- Quote issued and later corrected.

Slice every metric by broker, document type, rule version and model version.

## 8. AI/ML requirements

### Model behaviour

- Classify each attachment, extract fields, map columns and, from stage 3, draft a recommendation.
- Return structured output with source and confidence.
- Leave a value blank when the file does not support it. Never invent one.
- Never decline, approve or skip a referral.

### Evaluation

- Critical field accuracy 98% or more, all fields 95% or more.
- Document classification and column mapping 95% or more each.
- Claims matching 98% or more.
- High-risk referral recall 98% or more, precision 85% or more.
- Recommendations checked for grounding in the file and agreement with experts.
- Test set covers varied brokers, layouts and scans, with a held-out regression set run before every change.

## 9. Scope and prioritisation

- Stage 1, MVP: extraction, spreadsheet mapping, claims history, manager review of high-risk files (US-01, 02, 13, 08).
- Stage 2: workspace, missing-data checks, broker upload and alerts (US-03, 04, 09, 10).
- Stage 3: recommendations, workload tracking, COPE data, risk flags (US-05, 07, 12, 15).
- Stage 4: dashboard, broker tracking, catastrophe models (US-06, 11, 14).

Out of scope: automatic decline or approval, a new pricing model, and hazard tagging from building photos. The final MVP boundary is decision D1.

## 10. Dependencies, risks and assumptions

### Dependencies

- Access to the legacy underwriting system and rating engine.
- Written underwriting rules with a named owner.
- Claims data that can be matched to properties.
- Underwriter time for labelling and testing.

### Risks

- A wrongly read value sends a risky building down the standard path. Response: confidence flags, source links and recall tests.
- Underwriters accept recommendations without reading them. Response: show reasons and review override patterns.
- New broker layouts reduce accuracy. Response: monitor by broker and grow the regression set.
- Faster reading leaves queues and broker delays unchanged. Response: measure each step in Stage 0.
- Integration or labelling takes longer than planned. Response: confirm both before build.

### Assumptions

- The insurer can share real submissions for testing.
- The existing rating engine can be called or fed.
- Volume and cost assumptions are listed in Appendix B.

## 11. Release plan

- Weeks 1 to 8: MVP build, testing and release.
- Up to week 16: stage 2.
- Up to week 22: stage 3.
- Up to week 24: stage 4.

Launch gate: all critical test scenarios pass, at least 95% of all scenarios pass, no open critical or high-severity defects, and underwriting and risk sign-off.

After launch: watch missed referrals, field and quote corrections, overrides, processing success and audit completeness. The release method and stop rule are decision D15.

## 12. Open questions and decisions

### **Other open questions**

- Is US-09 Must Have or Should Have?
- Which high-risk cases fall outside the mandatory referral rules?
- Who owns and approves the underwriting rules?
- What makes an application eligible for the north star metric?
- Where may the data be stored, and for how long?

### **How to use the decision tracker**

Stage 0 closes every decision needed before build. For each one, compare the **choices**, then the PM fills in the decision, reason, owner and date, and sets the status. Costs are planning estimates in USD, based on the assumptions at the end.

### **Stage 0: discovery and decisions**

### Exit checklist

- [ ] Time per step measured: reading, queueing, waiting for brokers, review
- [ ] Sample of real submissions collected and labelled, with a held-out regression set
- [ ] Legacy underwriting system and rating engine access confirmed
- [ ] Underwriting rules written down and signed off by their owner
- [ ] Baselines recorded for turnaround, corrections and missed referrals
- [ ] Decisions D1 to D16 marked Decided

### **Scope decisions**

#### D1. What is in the MVP?

- **Choice A: current Stage 1** (extraction, spreadsheet mapping, claims history, manager review). Smallest build, but no upload and no missing-data check.
- **Choice B: Stage 1 plus US-04 and US-09.** Safer and usable end to end, with more build time.

Decision taken: **current Stage 1**

Why: MVP is considered as a proof of concept for the solution solving main points of UW Analysts, there upload and receiving of documents is not the main issue that is the bottleneck but the non-standard formatting of the documents received from the brokers is. Therefore MVP or stage 1 is solving for the standardization of the documents

Owner and date:

Status: Decided

#### D2. What counts as high risk on day one?

- **Choice A: fixed underwriting rules.** Auditable and available in the MVP.
- **Choice B: rules plus analyst flags (US-15 pulled forward).** Catches judgement cases, adds analyst workload.
- **Choice C: risk score model.** Needs claims outcomes and explainability, so it cannot lead the MVP.

Decision taken: **risk score model**

Why: The P&C Insurance risk is not just the claim history or the UW human judgement, the actuarial and catastrophic modeling solutions are standard in analyzing and explain the Risk for insuring an property for any Risks and generating the final quotes, hence certain rules can’t be made to highlight what is the high risk on day 1. However, once we have the scores on the account, we then can create an intelligent solution to help the UWs.

Owner and date:

Status: Revisit

### Block decisions

#### **D3. Intake: how do files arrive?**

- **Choice A: broker upload portal.** Clean metadata, but brokers must change habits.
- **Choice B: email inbox.** No behaviour change, messier matching and duplicates.
- **Choice C: both.** Best coverage, two paths to test.

Every choice needs virus scan, duplicate check and a manual queue for locked or corrupt files.

Decision taken:

Why:

Owner and date:

Status: Open

#### **D4. Parsing: how are pages read?**

- **Choice A: managed layout API for every PDF.** About 13,200 a month. Fastest to build.
- **Choice B: open-source parsing first, API for scans and hard layouts.** About 4,000 a month if 30% are scans. More engineering.
- **Choice C: self-hosted OCR.** Data stays inside, you carry accuracy and servers.

Spreadsheets use parsing libraries in every option.

Decision taken:

Why:

Owner and date:

Status: Open

#### **D5. Classify files**

- **Choice A: small LLM** (GPT-6 Luna or Claude Haiku 5.5 class). About 26 a month. No training data needed.
- **Choice B: mid-tier LLM** (GPT-6.2 Sol or Claude Sonnet 5.5 class). About 530 a month.
- **Choice C: fine-tuned small encoder from Hugging Face.** Cheap to run, needs a few thousand labelled files and upkeep.

Target: 95% or more.

Decision taken:

Why:

Owner and date:

Status: Open

#### **D6. Extract property fields**

- **Choice A: small LLM with a fixed JSON schema.** About 180 a month.
- **Choice B: mid-tier LLM.** About 3,500 a month, better on hard layouts.
- **Choice C: small first, mid-tier for failed checks.** Between the two, with routing to build.
- **Choice D: self-hosted open weights** (for example Qwen4-35B-A3B). About 5,800 to 10,000 a month for two GPUs, shared across blocks.

Targets: critical fields 98%, all fields 95%. Every value keeps its source page.

Decision taken:

Why:

Owner and date:

Status: Open

#### **D7. Map broker columns**

- **Choice A: synonym dictionary only.** Free and predictable, fails on new headers.
- **Choice B: small LLM for every sheet.** About 30 a month.
- **Choice C: dictionary first, small LLM for new headers, approved mappings saved per broker.** Cheapest to run well, more logic.

Target: 95% or more. Unmapped columns are always shown.

Decision taken:

Why:

Owner and date:

Status: Open

**D8. Rules engine**

- **Choice A: rules in application code.** Quick, but every change needs a release.
- **Choice B: versioned rule configuration owned by underwriting.** Testable and auditable, needs a small editor or review process.
- **Choice C: bought rules engine.** Richer tooling, licence and integration cost.

Decision taken:

Why:

Owner and date:

Status: Open

#### **D9. Match claims to the property**

- **Choice A: exact match on identifiers and address.** Few false matches, more missed ones.
- **Choice B: fuzzy matching with a review queue.** Higher coverage, adds manual work.

Target: 98% or more.

Decision taken:

Why:

Owner and date:

Status: Open

#### **D10. Recommendation (stage 3)**

- **Choice A: no AI recommendation, show rule results only.** Lowest risk, less time saved.
- **Choice B: mid-tier LLM with guideline retrieval.** About 2,000 a month.
- **Choice C: frontier LLM with guideline retrieval.** About 7,900 a month.

Any choice with AI must show reasons, cite file values and guideline clauses, and allow override.

Decision taken:

Why:

Owner and date:

Status: Open

### Platform decisions

#### D11. Where do models run?

- **Choice A: closed model APIs.** No servers, data leaves your environment.
- **Choice B: closed models inside the insurer’s cloud tenancy.** Better data control, model choice depends on the cloud.
- **Choice C: self-hosted open weights.** Most control, highest fixed cost and operating work. Check each licence.

Decision taken:

Why:

Owner and date:

Status: Open

#### D12. How are steps orchestrated?

- **Choice A: deterministic workflow.** Predictable, auditable, cannot skip referrals.
- **Choice B: workflow plus a limited agent for chasing brokers.** Less manual follow-up, needs limits and monitoring.
- **Choice C: agent runs the whole flow.** Flexible, hard to audit. Conflicts with the referral rule unless tightly fenced.

Decision taken:

Why:

Owner and date:

Status: Open

#### D13. Who checks low-confidence values?

- **Choice A: underwriter reviews every critical field.** Safest, least time saved.
- **Choice B: review only below a threshold set per field.** Faster, depends on reliable confidence checks.

Decision taken:

Why:

Owner and date:

Status: Open

### Quality and delivery decisions

#### D14. What must pass before launch?

Targets already set: high-risk recall 98%, referral precision 85%, all critical scenarios pass, 95% of all scenarios pass, no open critical or high defects, underwriting and risk sign-off, processing within 2 minutes.

- **Choice A: keep these targets.**
- **Choice B: tighten recall on named high-risk classes.** More referrals and analyst time.

Decision taken:

Why:

Owner and date:

Status: Open

#### D15. How is it released, and what stops it?

- **Choice A: shadow run, then pilot, then full release.** Slowest, lowest risk.
- **Choice B: pilot with selected brokers, then full release.** Faster, live quotes affected from the start.

Stop rule choices: **pause on one confirmed missed mandatory referral**, or **pause on a rate threshold over a set period**.

Decision taken:

Why:

Owner and date:

Status: Open

#### D16. Team, budget and timeline

- **Choice A: fund MVP only, weeks 1 to 8.** About 120,000 to 225,000.
- **Choice B: fund all four stages, weeks 1 to 24.** About 440,000 to 825,000.

Decision taken:

Why:

Owner and date:

Status: Open

## Appendix A: build tracker

### Stage 1: MVP

- [ ] US-01 Extract information from documents
- [ ] US-02 Standardise broker spreadsheets
- [ ] US-13 Claims history beside property data
- [ ] US-08 Manager review of high-risk applications

### Stage 2: workflow

- [ ] US-03 Underwriting workspace
- [ ] US-04 Missing and conflicting data checks
- [ ] US-09 Broker document submission
- [ ] US-10 Broker notifications

### Stage 3: risk

- [ ] US-05 AI recommendations
- [ ] US-07 Turnaround and workload tracking
- [ ] US-12 Structured COPE data
- [ ] US-15 Risk flags and shared assessment

### Stage 4: advanced

- [ ] US-06 Manager dashboard
- [ ] US-11 Broker status tracking
- [ ] US-14 Catastrophe models and explainable scores

## Appendix B: cost assumptions

- 44,000 submissions a month (2,000 a day), 30 PDF pages each.
- Tokens per submission, input and output: classify 5,000 and 200, extract 30,000 and 2,000, map 4,000 and 500, recommend 15,000 and 1,500. Add 30% for retries.
- Per million tokens, input and output: small 0.10 and 0.50, mid 2 and 10, frontier 8 and 40. List prices seen 30 December 2026.
- Layout parsing 10 per 1,000 pages. GPUs 4 to 7 per hour each.
- Cloud and monitoring 3,000 to 6,000 a month. Support team 20,000 to 37,500 a month.
- Team of about 10 at 8,000 to 15,000 per person a month. The 24 periods in the stage plan are read as weeks.
