# Evaluation, Testing, UAT & Success Metrics

## Commercial Property Insurance Quoting Solution

## Purpose

Define how the product will be evaluated, tested and accepted, and how its impact on quote speed, underwriting quality and business outcomes will be measured.

## Executive summary

The solution must improve quotation speed without weakening underwriting
controls. The case baseline is a six-day quote turnaround, and 35% of
good deals are lost because of slow quoting; faster competitors quote in
approximately 24 hours. A successful product must improve speed and
preserve risk quality simultaneously.

This framework separates AI/model evaluations, software testing, User
Acceptance Testing (UAT), and product/business metrics.

# 1. North Star Metric

## Safe 24-Hour Quote Rate

**Definition:** Percentage of eligible insurance applications that
receive an accurate quote within 24 hours and pass the required
underwriting risk controls.

**Formula:**

$$
\text{Safe 24-Hour Quote Rate} =
\frac{\text{Eligible applications quoted within 24 hours and passing risk controls}}
     {\text{Total eligible applications}}
\times 100
$$

  ------------------------------------------------------------------------
  Measure                              Case baseline Provisional target /
                                                     direction
  --------------------- ---------------------------- ---------------------
  Quote turnaround time                       6 days Within 24 hours for
                                                     eligible applications

  Good deals lost due                            35% Reduce materially;
  to slow quoting                                    establish a measured
                                                     post-launch target

  Safe 24-hour quote                    Not provided 80% initial planning
  rate                                               target
  ------------------------------------------------------------------------

The 80% target is a proposed planning assumption, not a result stated in
the case. Define eligibility consistently---for example, once minimum
required information is received. Do not exclude difficult submissions
merely because the system struggles to process them. A quote should not
count as successful if it has a material error or bypasses a mandatory
risk referral.

# 2. AI and system evaluations (Evals)

Evaluate each AI capability independently using representative, manually
verified test data. Include varied broker layouts, scanned and digital
PDFs, spreadsheet variants, incomplete submissions and conflicting
values. Maintain a held-out regression set for repeatable comparisons.

## 2.1 Document extraction -- US-01

  ------------------------------------------------------------------------
  Evaluation            Definition                      Provisional target
  --------------------- --------------------- ----------------------------
  Field extraction      Correct extracted                             ≥95%
  accuracy              fields / evaluated    
                        fields                

  Critical field        Insured name,                                 ≥98%
  accuracy              address, building     
                        value, occupancy and  
                        construction details  

  Document              Correctly identified                          ≥95%
  classification        document types /      
                        evaluated documents   

  Missing-field         Missing fields                                ≥95%
  detection             correctly identified  
                        / actual missing      
                        fields                

  Source traceability   Extracted values         100% for supported fields
                        linked to source      
                        page/location         

  Confidence            Low-confidence values  Validate by confidence band
  calibration           appropriately flagged 
  ------------------------------------------------------------------------

Test extracted address, construction type, building value, occupancy and
year built against a manually verified reference. Record field-level
errors and preserve the source location for each extracted value.

## 2.2 Spreadsheet standardization -- US-02

  ------------------------------------------------------------------------
  Evaluation            Definition                      Provisional target
  --------------------- --------------------- ----------------------------
  Column mapping        Broker columns mapped                         ≥95%
  accuracy              to the correct        
                        standard fields       

  Data normalization    Correct handling of                           ≥98%
  accuracy              units, dates,         
                        currencies and        
                        formats               

  Schema recognition    Supported layouts                             ≥95%
                        correctly recognized  
                        and processed         

  Duplicate detection   Duplicate records                             ≥98%
                        correctly identified  

  Data preservation     No unintended loss of                         100%
                        source information    
  ------------------------------------------------------------------------

Test multiple broker templates expressing the same concept with
different headers (e.g., Building Value, Property Valuation and Insured
Amount). Verify standardized output and preserve the original source.

## 2.3 Claims and risk monitoring -- US-08 and US-13

  ------------------------------------------------------------------------
  Evaluation            Definition                      Provisional target
  --------------------- --------------------- ----------------------------
  Claims matching       Claims associated                             ≥98%
  accuracy              with the correct      
                        property or policy    

  Claims retrieval      Relevant available                            ≥95%
  completeness          claims retrieved for  
                        a property            

  Risk referral recall  Known high-risk cases                         ≥98%
                        correctly flagged     

  Risk referral         Flagged cases that                            ≥85%
  precision             meet referral         
                        criteria              

  Mandatory referral    Cases meeting                                 100%
  compliance            mandatory rules       
                        escalated correctly   
  ------------------------------------------------------------------------

A false negative is a high-risk property incorrectly treated as
standard; a false positive is a standard property unnecessarily
referred. Prioritize recall for mandatory referral rules while
monitoring false positives. Agree thresholds with underwriting and risk
stakeholders.

## 2.4 AI underwriting recommendations -- US-05

  -----------------------------------------------------------------------
  Evaluation                          What to assess
  ----------------------------------- -----------------------------------
  Recommendation consistency          Similar applications receive
                                      appropriately consistent
                                      recommendations.

  Evidence grounding                  Recommendations are supported by
                                      actual property and claims
                                      information.

  Explanation accuracy                Explanations correctly represent
                                      contributing risk factors.

  Expert agreement                    Agreement with independent expert
                                      underwriter assessments.

  Unsupported content                 Frequency of recommendations
                                      containing unsupported facts.

  Override analysis                   Frequency, reasons and outcomes
                                      when underwriters modify
                                      recommendations.
  -----------------------------------------------------------------------

Do not use a low override rate as the sole measure of success. Correct
human overrides are an important safety mechanism.

## 2.5 CAT model integration and risk scoring -- US-14

-   Validate completeness and accuracy of COPE inputs.
-   Verify mapping of property and geographic information to the
    selected CAT model's input requirements.
-   Check that displayed outputs match vendor/model outputs and are
    interpreted correctly.
-   Validate risk-score explanations against documented model factors.
-   Test handling of unavailable, incomplete or unsupported model
    inputs.

Do not impose a universal model-accuracy threshold. Validation should
follow the selected vendor's documentation, peril coverage, output
definitions and approved model benchmarks.

# 3. Functional and non-functional testing

  -----------------------------------------------------------------------
  Test type               Scope                   Example
  ----------------------- ----------------------- -----------------------
  Unit testing            Individual functions    PDF extraction, field
                          and components          validation and column
                                                  mapping

  Integration testing     Connections between     Document AI to claims
                          services and data       data service
                          sources                 

  End-to-end testing      Complete application    Submission through
                          journey                 review, referral and
                                                  quote

  Regression testing      Previously working      Previously supported
                          features after changes  broker templates still
                                                  process

  Performance testing     Throughput, concurrency Expected daily volume
                          and response times      and peak concurrent
                                                  submissions

  Security testing        Authentication,         Broker cannot access
                          authorization and data  another broker's
                          protection              applications
  -----------------------------------------------------------------------

## 3.1 Edge cases to test

-   Password-protected, corrupted, scanned or low-quality PDFs.
-   Excel files with missing sheets, hidden columns, merged cells or
    unexpected headers.
-   Multiple properties in one submission and duplicate documents.
-   Conflicting building values across documents, currencies, units and
    date formats.
-   Missing construction, occupancy, protection or exposure information.
-   Duplicate or incorrectly matched claims records.
-   High-risk applications with incomplete documentation or mandatory
    referral triggers.
-   Broker resubmits documents; underwriter corrects extracted values;
    manager rejects or escalates a case.
-   Document-processing or claims-data service is unavailable.

## 3.2 Provisional non-functional targets

  -----------------------------------------------------------------------
  Metric                              Provisional target / requirement
  ----------------------------------- -----------------------------------
  Standard submission processing time ≤2 minutes, subject to document
                                      complexity and volume definition

  Application workspace loading       ≤3 seconds under agreed test
                                      conditions

  Availability                        ≥99.5%

  Concurrency                         Load-test against forecast peak
                                      concurrent users and submissions

  Audit logging                       100% of defined critical
                                      underwriting actions

  Unauthorized data access            Zero successful unauthorized access
                                      in security testing
  -----------------------------------------------------------------------

# 4. User Acceptance Testing (UAT)

UAT should be performed by representatives of all four personas using
realistic, preferably de-identified, broker submissions. For the
absolute MVP, prioritize extraction, spreadsheet standardization,
high-risk monitoring and historical claims review.

## 4.1 UAT scenarios by persona

  -----------------------------------------------------------------------
  Persona                 UAT scenario            Expected outcome /
                                                  acceptance evidence
  ----------------------- ----------------------- -----------------------
  Priya -- Underwriter    Upload PDF and extract  Critical fields are
                          property details        correct and traceable
                                                  to source pages.

  Priya -- Underwriter    Process different       Fields are standardized
                          broker spreadsheets     without manual
                                                  restructuring;
                                                  exceptions are visible.

  Priya -- Underwriter    Review historical       Relevant claims are
                          claims                  associated with the
                                                  correct property and
                                                  traceable.

  Rajesh -- Manager       Review high-risk        Mandatory referral
                          applications            cases are visible and
                                                  cannot bypass required
                                                  approval.

  Rajesh -- Manager       Review an application   Missing information and
                          with missing            its status are clearly
                          information             visible.

  Ananya -- Broker        Submit supported        Files upload
                          document formats        successfully and are
                                                  associated with the
                                                  correct application.

  Ananya -- Broker        Respond to a            New documents attach to
                          missing-document        the original
                          request                 application without
                                                  unnecessary
                                                  duplication.

  Vikram -- Risk Analyst  Review COPE and claims  Property information is
                          information             consolidated, traceable
                                                  and correctable.

  Vikram -- Risk Analyst  Flag a high-risk        Underwriter receives
                          property                the flag, reason and
                                                  supporting evidence.
  -----------------------------------------------------------------------

## 4.2 UAT exit criteria

  Measure                               Provisional acceptance threshold
  ----------------------------------- ----------------------------------
  Critical UAT scenarios passed                                     100%
  Overall UAT scenarios passed                                      ≥95%
  Open critical defects                                                0
  Open high-severity defects                                           0
  User task completion rate                                         ≥90%
  Underwriting stakeholder sign-off                             Required
  Risk stakeholder sign-off                                     Required

# 5. Product metrics after launch

## 5.1 Business outcome metrics

  -----------------------------------------------------------------------
  Metric                  Definition / purpose    Direction
  ----------------------- ----------------------- -----------------------
  Quote turnaround time   Time from complete      Decrease
                          submission to quote     
                          issuance                

  Safe 24-hour quote rate Eligible applications   Increase
                          quoted within 24h and   
                          passing risk controls   

  Good-deal loss rate due Good opportunities lost Decrease
  to delay                because the quote was   
                          late                    

  Quote conversion rate   Issued quotes converted Increase
                          into policies           

  Risk-adjusted           Profitability of        Maintain / improve
  profitability           written business        
                          considering claims and  
                          exposure                
  -----------------------------------------------------------------------

## 5.2 Operational efficiency metrics

  -----------------------------------------------------------------------
  Metric                              Definition
  ----------------------------------- -----------------------------------
  Average processing time             Active time spent processing one
                                      application.

  Manual effort reduction             Reduction in manual data-entry and
                                      document-review effort against
                                      baseline.

  Applications per underwriter        Completed applications per
                                      underwriter per day, segmented by
                                      complexity.

  Rework rate                         Share of applications requiring
                                      repeated processing due to errors
                                      or missing information.

  Document processing success rate    Share of submissions processed
                                      successfully without technical
                                      failure.
  -----------------------------------------------------------------------

## 5.3 AI quality metrics

  -----------------------------------------------------------------------
  Metric                              Definition
  ----------------------------------- -----------------------------------
  Extraction accuracy                 Correctly extracted fields divided
                                      by evaluated fields.

  Column mapping accuracy             Correctly mapped columns divided by
                                      evaluated columns.

  Critical field error rate           Incorrect critical fields divided
                                      by evaluated critical fields.

  Human correction rate               Extracted fields corrected by users
                                      divided by fields reviewed.

  Risk referral recall                Actual high-risk cases correctly
                                      flagged divided by all actual
                                      high-risk cases.

  Recommendation override rate        Recommendations overridden divided
                                      by recommendations reviewed;
                                      analyze reasons and outcomes.
  -----------------------------------------------------------------------

## 5.4 Risk and governance metrics

  -----------------------------------------------------------------------
  Metric                              Purpose
  ----------------------------------- -----------------------------------
  Missed high-risk referral rate      Detect high-risk properties
                                      incorrectly treated as standard.

  Mandatory referral compliance       Confirm required approvals and
                                      escalation rules are followed.

  Material quote correction rate      Detect significant corrections
                                      after quote issuance.

  Risk analyst escalation rate        Monitor specialist-review demand
                                      and trends.

  Audit trail completeness            Confirm critical decisions and
                                      changes are traceable.

  Claims and exposure data quality    Monitor accuracy and completeness
                                      of information used in risk
                                      decisions.
  -----------------------------------------------------------------------

## 5.5 User adoption metrics

  -----------------------------------------------------------------------
  Metric                              Purpose
  ----------------------------------- -----------------------------------
  Weekly active underwriters          Measure adoption by underwriting
                                      staff.

  Share of applications processed in  Measure workflow penetration.
  the new system                      

  AI suggestion acceptance rate       Understand recommendation use
                                      alongside overrides and outcomes.

  User task completion rate           Measure whether users can complete
                                      intended workflows.

  User satisfaction (CSAT)            Measure user-perceived usefulness
                                      and experience.

  Time saved per underwriter          Measure reduction in manual
                                      processing effort.
  -----------------------------------------------------------------------

# 6. Measurement by delivery stage

  ---------------------------------------------------------------------------
  Stage             Focus             Metrics to emphasize  Success signal
  ----------------- ----------------- --------------------- -----------------
  Stage 1 --        Document          Extraction, mapping,  Structured
  Absolute MVP      intelligence and  claims matching,      information is
                    risk visibility   referral recall       available with
                                                            less manual
                                                            preparation;
                                                            mandatory risk
                                                            cases are
                                                            visible.

  Stage 2 --        Application       Missing-information   Fewer incomplete
  Workflow          validation and    detection, submission submissions and
                    broker experience success, rework,      less
                                      processing time       back-and-forth.

  Stage 3 -- Risk   Recommendations   Recommendation        Decision support
  enhancement       and risk workflow quality, override     improves without
                                      reasons, referral     weakening risk
                                      compliance, workload  controls.

  Stage 4 --        CAT integration   COPE input quality,   More transparent
  Advanced          and management    model-output          and risk-informed
  intelligence      visibility        consistency, quote    quoting.
                                      turnaround,           
                                      conversion            
  ---------------------------------------------------------------------------

# 7. Instrumentation: events and data to capture

Reliable metrics require consistent event capture for every application.
Use a stable application ID and timestamps, and record actor, source and
outcome where appropriate.

  -----------------------------------------------------------------------
  Event                               Data to capture
  ----------------------------------- -----------------------------------
  Application received                Application ID, broker ID, received
                                      timestamp, submission channel.

  Document uploaded                   Document ID/type/format, upload
                                      timestamp, version and processing
                                      status.

  Extraction completed                Processing time, extracted fields,
                                      confidence, source location and
                                      model/version.

  Data corrected                      Original and corrected value,
                                      field, user, timestamp and
                                      correction reason where available.

  Validation completed                Missing/conflicting fields,
                                      validation outcome and resolution
                                      status.

  Claims retrieved                    Matched claims, source, matching
                                      status and review outcome.

  Risk assessed                       Risk flags, referral reasons,
                                      rules/model version, reviewer and
                                      outcome.

  Manager approval                    Approval/rejection, timestamp,
                                      comments and escalation path.

  Quote generated                     Quote timestamp, quote ID, premium,
                                      status and material revision
                                      history.

  Quote outcome                       Accepted/rejected/expired and
                                      reason where available.
  -----------------------------------------------------------------------

# 8. Continuous evaluation loop

1.  **Application submitted:** capture broker documents and property
    data.
2.  **AI processes information:** classify, extract, map and validate.
3.  **Human review and corrections:** record underwriter and risk
    analyst decisions.
4.  **Capture evaluation data:** store errors, corrections, overrides
    and outcomes.
5.  **Re-evaluate models and workflows:** run regression tests, monitor
    quality and improve the system.

Maintain a versioned evaluation dataset with representative broker
templates and edge cases. Review performance by document type,
broker/template, field, property segment and model version so aggregate
scores do not hide weak segments.

# 9. Executive scorecard

  Category       Primary metric                                          Provisional target
  -------------- ------------------------------------ -------------------------------------
  North Star     Safe 24-hour quote rate                                               ≥80%
  Speed          Quote turnaround time                  ≤24 hours for eligible applications
  AI quality     Critical field extraction accuracy                                    ≥98%
  Data quality   Spreadsheet mapping accuracy                                          ≥95%
  Risk           Mandatory referral compliance                                         100%
  Risk           High-risk referral recall                                             ≥98%
  Productivity   Manual processing time                                      Reduce by ≥50%
  Business       Good-deal loss rate due to delays                          Reduce from 35%

All targets are provisional planning targets, not observed company
results. Establish baseline values during discovery/pilot, then approve
targets with underwriting, risk, product and engineering stakeholders.

# 10. Documentation gaps to resolve

1.  **Technical diagram:** The diagram includes a "Tag photos -- Visible
    hazards" capability. Remove or explicitly position this as a
    separate future capability unless photo-based hazard analysis is in
    scope. The revised US-12 focuses on structured COPE information.
2.  **US-09 priority:** The user story table marks US-09 as Must Have,
    while an earlier prioritization marked it Should Have. Align
    priority across the backlog, delivery stages and Gantt.
3.  **Functional diagram:** Confirm that the diagram reflects the agreed
    MVP and later-stage scope. Distinguish rules-based high-risk
    referral in the MVP from later AI recommendations and CAT model
    outputs.

# 11. Recommended operating principle

> We are not measuring how much AI the system uses. We are measuring how
> much faster the insurer can issue accurate, risk-compliant quotes.

Use **Safe 24-Hour Quote Rate** as the North Star. Protect it with
guardrails for underwriting accuracy, mandatory high-risk referral
compliance, material quote correction rate and risk-adjusted
profitability. Use AI quality, operational efficiency and adoption
metrics to explain why the outcome is improving---or not.
