**Case 01. Slow Quotes in Commercial Property Insurance**

**Context:** A mid-sized business insurer has 120 underwriters. Every day, each person manually reads 15 to 20 insurance requests sent by brokers, which include messy PDFs, past claim spreadsheets, and building photos.

**Problem Statement:** The company loses 35% of good deals because it takes them 6 days to send a price quote, while faster rivals quote in 24 hours. Hiring more people is too expensive, and older software failed because every broker uses a different spreadsheet layout. You need to speed up quoting without accidentally insuring risky buildings that lose money.

**Users**

**Priya Sharma**, 32 years F, ***Senior Underwriting Analyst*** (Commercial Property Insurance)**,** 7 YOE  
Technical skills: Excel, PDF readers, legacy underwriting software  
Goal: Evaluate applications accurately and generate quotes faster.  
  
**Key attributes**

- Detail-oriented and analytical.

- Experienced in commercial property risk evaluation.

- Handles approximately 15–20 applications daily.

- Comfortable with spreadsheets but struggles with inconsistent document structures.

- Responsible for making or supporting underwriting recommendations.

**Daily pain areas**

1.  Receives applications in different formats from multiple brokers.

2.  Manually extracts property details from lengthy PDFs.

3.  Spends significant time matching information across claim histories, spreadsheets and photographs.

4.  Repeatedly enters the same information into internal systems

5.  Struggles to identify missing or contradictory information.

6.  Takes several days to complete assessments and prepare quotes.

7.  Feels pressure to work faster without overlooking potential risks.

**Interaction with previous technology**

- Uses legacy underwriting software to enter applicant and property information.

- Uploads or references broker documents manually.

- Uses Excel to organize historical claims and property information.

- Relies on manual interpretation because the old system cannot handle different spreadsheet layouts.

- Previous technology offers limited document extraction and automation.

- Often switches between multiple applications to complete one assessment.

**Persona statement:** "I want a system that can automatically understand different insurance documents and organize all the relevant information so I can focus on evaluating risks instead of spending hours on manual data entry."

**Rajesh Mehta,** 43 years M, ***Underwriting Manager*** (Commercial Property Underwriting), 17 YOE  
**Technical skills:** Underwriting platforms, Excel, reporting dashboards**  
Goal:** Improve team productivity while maintaining underwriting quality and profitability.

**Key attributes**

- Strong leadership and decision-making skills.

- Deep understanding of commercial insurance policies.

- Manages a team of approximately 15–20 underwriters.

- Accountable for underwriting performance and risk exposure.

- Focuses on operational efficiency and business growth.

**Daily pain areas**

1.  Struggles to monitor the status of applications across the team.

2.  Faces pressure to reduce the six-day quote turnaround time.

3.  Finds it difficult to balance quote speed with underwriting accuracy.

4.  Has limited visibility into why applications are delayed.

5.  Worries about high-risk properties being approved incorrectly.

6.  Cannot easily identify workload distribution and underwriter bottlenecks.

7.  Faces pressure from senior leadership due to lost business opportunities.

**Interaction with previous technology**

- Uses legacy underwriting software to review applications and underwriting decisions.

- Relies on Excel reports to monitor team performance.

- Depends on underwriters to manually communicate application status.

- Uses historical reports to evaluate underwriting performance.

- Cannot easily obtain consolidated insights across differently structured broker submissions.

- Has limited automated alerts for missing information and potential risk exposure.

**Persona statement:** "I need real-time visibility into my team's underwriting pipeline and reliable risk insights so we can issue competitive quotes quickly without exposing the company to unnecessary losses."

**Ananya Kapoor,** 30 years F, ***Commercial Insurance Broker*** (Insurance Brokerage Firm), 6 YOE  
**Technical skills:** Excel, email, CRM and insurance portals  
**Goal:** Obtain competitive insurance quotes quickly and retain clients.

**Key attributes**

- Customer-focused and relationship-oriented.

- Manages multiple commercial clients.

- Coordinates between business owners and insurance companies.

- Frequently handles property details, claim histories and supporting documents.

- Works under tight client deadlines.

**Daily pain areas**

1.  Collects property information and documents from multiple clients.

2.  Receives information in inconsistent formats and sometimes incomplete submissions.

3.  Has to prepare and share different spreadsheets and supporting documents.

4.  Waits several days for insurance companies to respond with quotes.

5.  Finds it difficult to provide timely updates to clients.

6.  Risks losing clients when competing insurers respond faster.

7.  Repeatedly follows up with underwriters for application status.

**Interaction with previous technology**

- Primarily communicates with underwriters through email and phone.

- Sends applications as PDFs, Excel spreadsheets and photographs.

- Uses insurer portals or email to submit supporting documentation.

- Has limited visibility into the internal underwriting workflow.

- Cannot easily track missing documents or assessment progress.

- Often needs to resubmit information when formats are incompatible with insurer systems.

**Persona statement:** "I want to submit client information easily, regardless of the document format, and receive timely updates and quotations so I can deliver a better experience to my clients."

**Vikram Singh,** 38 years M, ***Property Risk Analyst*** (Risk Assessment and Loss Prevention), 11 YOE *  
***Technical skills:** Excel, risk assessment tools, property inspection reports*  
***Goal:** Identify potentially hazardous properties and prevent avoidable insurance losses.

**Key attributes**

- Analytical and investigative mindset.

- Strong knowledge of commercial property hazards.

- Experienced in evaluating building conditions and historical claims.

- Pays close attention to fire safety, structural conditions and environmental exposure.

- Supports underwriters with technical risk recommendations.

**Daily pain areas**

1.  Reviews property photographs and inspection documents manually.

2.  Struggles to obtain complete and consistent property information.

3.  Needs to cross-reference historical claims with current property conditions.

4.  Finds it difficult to identify potential hazards across large volumes of applications.

5.  Spends time requesting missing technical information.

6.  Faces pressure to complete risk assessments quickly.

7.  Worries that important risk indicators may be overlooked due to manual processing.

**Interaction with previous technology**

- Uses legacy underwriting software to access property and policy information.

- Reviews building photographs and inspection reports outside the main system.

- Uses Excel to analyze historical claims and property risk information.

- Relies heavily on manual judgment to identify potential hazards.

- Has limited automated capabilities for analyzing property images and identifying risk indicators.

- Often shares risk findings with underwriters through emails or separate reports.

**Persona statement:** "I need a reliable way to identify property hazards and connect building conditions with historical claims so that high-risk properties are flagged before an insurance quote is issued."

**User Stories**

| **ID**                   | **User story**                                                                                                                                                                                                                                          | **Priority** |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| **Underwriting Analyst** |                                                                                                                                                                                                                                                         |              |
| US-01                    | As an Underwriting Analyst, I want the system to **automatically extract relevant information** from uploaded PDFs, Excel files and other documents, so that I can reduce manual data entry.                                                            | Must Have    |
| US-02                    | As an Underwriting Analyst, I want the system to recognize and **standardize information from different broker spreadsheet formats**, so that I can process applications without manually rearranging data.                                             | Must Have    |
| US-03                    | As an Underwriting Analyst, I want to **view all application details**, **historical claims and property information** in one centralized workspace, so that I can evaluate applications without switching between multiple tools.                      | Should Have  |
| US-04                    | As an Underwriting Analyst, I want the system to **highlight missing**, **inconsistent** or **conflicting information**, so that I can request corrections before proceeding with underwriting.                                                         | Must Have    |
| US-05                    | As an Underwriting Analyst, I want **AI-generated underwriting recommendations** with supporting explanations, so that I can make informed decisions and prepare quotes faster.                                                                         | Should Have  |
| **Underwriting Manager** |                                                                                                                                                                                                                                                         |              |
| US-06                    | As an Underwriting Manager, I want a **centralized dashboard** showing all applications and their current processing status, so that I can monitor the underwriting pipeline.                                                                           | Should Have  |
| US-07                    | As an Underwriting Manager, I want to **track quote turnaround time** and **underwriter workload**, so that I can identify bottlenecks and distribute work efficiently.                                                                                 | Should Have  |
| US-08                    | As an Underwriting Manager, I want to **review and monitor high-risk applications** and underwriting recommendations, so that I can ensure that risky properties are not approved without proper evaluation.                                            | Must Have    |
| **Insurance Broker**     |                                                                                                                                                                                                                                                         |              |
| US-09                    | As an Insurance Broker, I want to **upload insurance applications and supporting documents** in different formats, so that I don't have to restructure my files according to a fixed template.                                                          | Must Have    |
| US-10                    | As an Insurance Broker, I want to receive notifications about **missing or incomplete application information**, so that I can provide the required details without unnecessary delays.                                                                 | Should Have  |
| US-11                    | As an Insurance Broker, I want to **track the status of submitted insurance applications** and receive quote updates, so that I can keep my clients informed and respond to them promptly.                                                              | Could Have   |
| **Risk Analyst**         |                                                                                                                                                                                                                                                         |              |
| US-12                    | As a Risk Analyst, I want the system to **capture and consolidate structured COPE (Construction, Occupancy, Protection and Exposure)** information for insured properties, so that I can evaluate property characteristics and support risk assessment. | Should Have  |
| US-13                    | As a Risk Analyst, I want to view **historical claims alongside current property information**, so that I can identify recurring risk patterns and potential loss exposure.                                                                             | Must Have    |
| US-14                    | As a Risk Analyst, I want the system to **incorporate relevant catastrophe model outputs into property risk assessment** **and present explainable risk scores**, so that I can prioritize properties requiring further investigation.                  | Could Have   |
| US-15                    | As a Risk Analyst, I want to flag **high-risk properties** and **share my assessment with underwriters**, so that potentially unprofitable properties receive additional review before quotation.                                                       | Must Have    |
