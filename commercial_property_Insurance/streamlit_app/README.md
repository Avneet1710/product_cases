# QuoteOps — Commercial Property Submission Intelligence

A Streamlit prototype based on the commercial property insurance product case in this repository.

## Product focus
Accelerate commercial-property quote turnaround from a six-day baseline toward a 24-hour response while maintaining underwriting controls. The product bet is AI-assisted document extraction and broker spreadsheet normalisation, paired with visible risk referrals and human underwriter decisions.

## Included
- Manager dashboard with queue ageing and a Safe 24-Hour Quote Rate calculation based on recorded quote issuance timestamps
- Underwriting queue prioritised by referral and elapsed time
- Submission workbench with editable extracted values, confidence, source references, claims context and decision audit events
- Manager / risk referral review gate before a referred submission can proceed
- External quote-issuance timestamp capture; QuoteOps does not generate or bind quote terms
- Local file intake for PDF, Excel, CSV and image attachments
- Baseline PDF text extraction and spreadsheet header normalisation
- PRD-aligned evaluation target scorecard and audit CSV export

## Run locally
From this directory:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy
For a Streamlit Community Cloud deployment, select this repository, the `main` branch, and set the app file path to `commercial_property_Insurance/streamlit_app/app.py`.

## Prototype boundaries
The source case repository contains design documents, not production models or datasets. This app uses synthetic examples and baseline parsers. It does not connect to an insurer rating engine, claims platform, catastrophe model or hosted OCR/LLM provider. It does not approve, decline or price policies, nor tag photo hazards. Underwriters retain all decisions. Configure production authentication, role-based access, encryption, data retention, malware scanning, audit retention and integrations before using real submissions. Validate quote eligibility and clock definitions with business and risk owners before treating the metric as production reporting.
