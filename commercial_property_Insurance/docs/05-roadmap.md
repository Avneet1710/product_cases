# Delivery Roadmap
## Case 01 — Slow Quotes in Commercial Property Insurance

> **Planning view:** Provisional 24-week roadmap, delivered through 12 two-week sprints. The schedule is indicative and should be re-estimated after technical discovery, data assessment, and engineering planning.

## 1. Delivery stages

### Stage 1 — Absolute MVP
**Timeline:** Weeks 1–8  
**Theme:** Foundation

- **US-01** — Automated information extraction
- **US-02** — Spreadsheet format standardization
- **US-08** — High-risk application monitoring
- **US-13** — Historical claims and property information

**Goal:** Establish document intelligence and basic risk visibility.

**Exit outcome:** Underwriters can access standardized application information and relevant claims context, while applications meeting approved high-risk referral rules are visible for review.

### Stage 2 — Application validation and workflow
**Timeline:** Weeks 7–14  
**Theme:** Workflow

- **US-03** — Centralized underwriting workspace
- **US-04** — Missing and conflicting information detection
- **US-09** — Broker document submission
- **US-10** — Broker notifications

**Goal:** Reduce manual coordination and application-processing delays.

**Exit outcome:** Users can review application information in one workspace, identify data gaps, and coordinate missing information with brokers.

### Stage 3 — Risk assessment enhancement
**Timeline:** Weeks 13–20  
**Theme:** Risk intelligence

- **US-05** — AI underwriting recommendations
- **US-07** — Quote turnaround and workload tracking
- **US-12** — Structured COPE information
- **US-15** — Risk flagging and assessment sharing

**Goal:** Improve underwriting decisions and risk assessment workflows.

**Exit outcome:** Underwriters and risk analysts have better-supported recommendations, structured property information, and a clear process for escalating risk concerns.

### Stage 4 — Advanced intelligence and experience
**Timeline:** Weeks 19–24  
**Theme:** Advanced capabilities

- **US-06** — Management dashboard
- **US-11** — Broker application tracking
- **US-14** — CAT model integration and explainable risk scoring

**Goal:** Improve transparency, advanced risk insights and management visibility.

**Exit outcome:** Managers and brokers have better workflow visibility, and CAT model outputs can be incorporated where vendor access, licensing, data readiness, and model governance allow.

## 2. Detailed provisional Gantt chart

The following chart maps the 15 user stories and supporting engineering activities across 24 weeks.

Each column represents an active two-week sprint. Overlapping stages indicate parallel workstreams.

### Legend
🟩 Stage 1 – Absolute MVP 
🟦 Stage 2 – Application validation and workflow 
🟧 Stage 3 – Risk assessment enhancement 
🟪 Stage 4 – Advanced intelligence and experience 
⬜ Foundation activities

### 24-week Gantt chart

| Workstream | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | S10 | S11 | S12 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Foundation** | | | | | | | | | | | | |
| Discovery & requirements | ⬜ | ⬜ | | | | | | | | | | |
| Architecture & data assessment | ⬜ | ⬜ | | | | | | | | | | |
| **Stage 1 – Absolute MVP** | | | | | | | | | | | | |
| US-01 Document extraction | 🟩 | 🟩 | 🟩 | | | | | | | | | |
| US-02 Format standardization | | | 🟩 | 🟩 | | | | | | | | |
| US-13 Claims data integration | | | 🟩 | 🟩 | | | | | | | | |
| US-08 High-risk monitoring | | | | 🟩 | | | | | | | | |
| MVP integration & UAT | | | | 🟩 | | | | | | | | |
| **Stage 2 – Application workflow** | | | | | | | | | | | | |
| US-03 Centralized workspace | | | | | 🟦 | 🟦 | | | | | | |
| US-04 Data validation | | | | | | 🟦 | 🟦 | | | | | |
| US-09 Broker submission | | | | | | 🟦 | 🟦 | | | | | |
| US-10 Broker notifications | | | | | | | 🟦 | | | | | |
| Stage 2 integration & UAT | | | | | | | 🟦 | | | | | |
| **Stage 3 – Risk enhancement** | | | | | | | | | | | | |
| US-12 Structured COPE information | | | | | | | 🟧 | 🟧 | | | | |
| US-05 AI recommendations | | | | | | | | 🟧 | 🟧 | | | |
| US-07 Turnaround & workload tracking | | | | | | | | 🟧 | 🟧 | | | |
| US-15 Risk flagging & assessment | | | | | | | | | 🟧 | 🟧 | | |
| Stage 3 integration & UAT | | | | | | | | | | 🟧 | | |
| **Stage 4 – Advanced experience** | | | | | | | | | | | | |
| US-06 Management dashboard | | | | | | | | | | 🟪 | 🟪 | |
| US-11 Broker application tracking | | | | | | | | | | | 🟪 | |
| US-14 CAT model integration | | | | | | | | | | 🟪 | 🟪 | 🟪 |
| Final testing & deployment | | | | | | | | | | | | 🟪 |

### Sprint timeline

| Sprint | Weeks | Planned focus |
|---|---:|---|
| Sprint 1 | 1–2 | Discovery, requirements, architecture and data assessment |
| Sprint 2 | 3–4 | US-01 initial extraction pipeline and document handling |
| Sprint 3 | 5–6 | US-01, US-02 and US-13 implementation |
| Sprint 4 | 7–8 | US-08, MVP integration, UAT and release |
| Sprint 5 | 9–10 | US-03 centralized workspace |
| Sprint 6 | 11–12 | US-03, US-04 and US-09 |
| Sprint 7 | 13–14 | US-04, US-09, US-10 and US-12 foundations |
| Sprint 8 | 15–16 | US-05, US-07 and US-12 |
| Sprint 9 | 17–18 | US-05, US-07 and US-15 |
| Sprint 10 | 19–20 | US-15, Stage 3 integration and UAT |
| Sprint 11 | 21–22 | US-06, US-11 and US-14 |
| Sprint 12 | 23–24 | Final testing, deployment and handover |

### Key milestones

| Milestone | Target |
|---|---|
| Discovery and architecture complete | End of Sprint 2 |
| MVP release | End of Sprint 4 |
| Application workflow release | End of Sprint 7 |
| Risk enhancement release | End of Sprint 10 |
| Final product release | End of Sprint 12 |

### Planning assumptions

- The roadmap uses a provisional 24-week delivery window.
- Each sprint represents two weeks.
- Stages intentionally overlap to support parallel development.
- MVP high-risk monitoring uses existing approved underwriting rules and referral thresholds.
- CAT model integration depends on provider access, licensing, input-data readiness and model governance.
- The timeline is provisional and should be refined after technical discovery and engineering estimation.

**Schedule note:** Stages intentionally overlap so the next workstream can begin while the previous stage completes integration, UAT, and release activities. The chart is a planning view, not a confirmed engineering estimate. US-14 remains conditional on CAT model provider access, licensing, input-data readiness, and model governance.

### Sprint-by-sprint view

| Sprint | Weeks | Planned focus |
|---|---:|---|
| Sprint 1 | 1–2 | Discovery, requirements, architecture and data assessment |
| Sprint 2 | 3–4 | US-01 initial extraction pipeline and document handling |
| Sprint 3 | 5–6 | US-01, US-02 and US-13 implementation |
| Sprint 4 | 7–8 | US-08, MVP integration, UAT and release |
| Sprint 5 | 9–10 | US-03 centralized workspace |
| Sprint 6 | 11–12 | US-03, US-04 and US-09 |
| Sprint 7 | 13–14 | US-04, US-09, US-10 and US-12 foundations |
| Sprint 8 | 15–16 | US-05, US-07 and US-12 |
| Sprint 9 | 17–18 | US-05, US-07 and US-15 |
| Sprint 10 | 19–20 | US-15, Stage 3 integration and UAT; CAT integration feasibility checkpoint |
| Sprint 11 | 21–22 | US-06, US-11 and US-14, subject to model integration readiness |
| Sprint 12 | 23–24 | Final testing, CAT integration validation, deployment and handover |

## 3. Sprint plan

| Sprint | Weeks | Planned focus |
|---|---:|---|
| Sprint 1 | 1–2 | Discovery, requirements, architecture and data assessment |
| Sprint 2 | 3–4 | US-01 initial extraction pipeline and document handling |
| Sprint 3 | 5–6 | US-01, US-02 and US-13 implementation |
| Sprint 4 | 7–8 | US-08, MVP integration, UAT and release |
| Sprint 5 | 9–10 | US-03 centralized workspace |
| Sprint 6 | 11–12 | US-03, US-04 and US-09 |
| Sprint 7 | 13–14 | US-04, US-09, US-10 and US-12 foundations |
| Sprint 8 | 15–16 | US-05, US-07 and US-12 |
| Sprint 9 | 17–18 | US-05, US-07 and US-15 |
| Sprint 10 | 19–20 | US-15, Stage 3 integration and UAT; CAT integration feasibility checkpoint |
| Sprint 11 | 21–22 | US-06, US-11 and US-14, subject to model integration readiness |
| Sprint 12 | 23–24 | Final testing, CAT integration validation, deployment and handover |

## 4. Key milestones

| Milestone | Target | Expected result |
|---|---:|---|
| Technical foundation established | Week 4 | Architecture and data-source assessment completed; initial extraction pipeline available |
| **Stage 1 — MVP release** | **Week 8** | US-01, US-02, US-08 and US-13 delivered and validated |
| Stage 2 — Workflow release | Week 14 | Central workspace, validation and broker submission/notification workflow available |
| Stage 3 — Risk enhancement release | Week 20 | COPE information, AI recommendations and risk escalation workflow available |
| Stage 4 — Final release | Week 24 | Management and broker visibility delivered; CAT integration validated if dependencies are met |

## 5. Dependencies and delivery risks

| Dependency / risk | Potential schedule or product impact | Mitigation / action |
|---|---|---|
| Broker document variability | Extraction and spreadsheet mapping may take longer to reach acceptable quality | Collect representative broker samples early and test against a labelled benchmark |
| Historical claims data access and quality | US-13 may be delayed by data access, matching, or integration issues | Profile source data and confirm access during Stage 1 |
| Existing underwriting referral rules | US-08 cannot be implemented reliably without agreed high-risk criteria | Confirm approved rules and thresholds with underwriting and risk stakeholders |
| COPE data completeness | Incomplete property data may limit risk assessment | Define required fields, accepted values, and validation rules |
| CAT model provider access, licensing, and APIs | US-14 may require longer lead time or may not be feasible in the planned window | Run a technical feasibility spike early; keep Stage 4 scope conditional |
| AI recommendation reliability | Unsupported recommendations could introduce underwriting risk | Require evidence grounding, human review, audit trails, and controlled rollout |
| Broker portal / submission scope | US-09 is in Stage 2, while the MVP still needs an intake route | Confirm whether Stage 1 uses existing email or file intake, or whether broker-facing submission must move earlier |

## 6. Planning assumptions

- The roadmap spans 24 weeks and assumes 12 two-week sprints.
- Product, UX, engineering, data, underwriting, and risk stakeholders are available for discovery and reviews.
- Stage 1 uses existing approved underwriting rules for high-risk monitoring; it does not depend on the later CAT model integration.
- Historical claims data can be accessed or exported for Stage 1 integration and evaluation.
- Stage 4 CAT model integration is conditional on vendor selection, licensing, input-data readiness, and model governance.
- UAT and release readiness checks are included in each stage rather than postponed until the end.
- Dates and durations must be re-estimated after discovery and technical spikes.

## 7. Recommended delivery governance

At the end of each stage:

1. Review functional acceptance criteria and critical defects.
2. Review AI evaluation results against the agreed benchmark.
3. Confirm underwriting and risk stakeholder sign-off.
4. Review operational metrics and user feedback from the previous release.
5. Reassess dependencies, scope, and estimates for the next stage.
6. Update the roadmap and communicate any changes to stakeholders.

> **Roadmap principle:** Deliver document intelligence and basic risk visibility first, improve the end-to-end workflow next, then add more advanced risk intelligence and management experience. Speed improvements must not bypass mandatory underwriting controls.
