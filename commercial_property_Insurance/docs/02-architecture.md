# Architecture

## Functional flow

```mermaid
flowchart TD
  A[Broker submits files] --> B[Read and standardise]
  B --> C{Complete and consistent?}
  C -- No --> D[Broker notified and fixes gaps]
  D --> A
  C -- Yes --> E{Risk triage by rules and claims}
  E -- High risk --> F[Risk analyst review]
  E -- Standard --> G[Underwriter decides]
  F --> G
  G -- High risk --> H[Manager approves]
  G -- Standard --> I[Quote to broker]
  H --> I
```

## Technical architecture

```mermaid
flowchart TD
  P[Broker portal and email] --> S[File store]
  S --> AI[AI: classify, extract, map columns]
  AI --> R[Submission record: value, source, confidence, edits]
  R --> D[Rules engine, claims and COPE data, CAT model]
  R --> REC[AI: recommendation, stage 3]
  D --> U[Underwriter, risk analyst, manager]
  REC --> U
  U --> Q[Rating engine and underwriting system]
  U -. corrections .-> AI
```

A deterministic workflow runs the steps. It is not an agent, so referrals cannot be skipped and each step can be audited. An audit log and monitoring cover every layer.
