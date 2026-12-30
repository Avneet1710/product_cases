# QuoteOps — Commercial Property Submission Intelligence

A Streamlit prototype based on the commercial property insurance product case in this repository.

## Product focus
Accelerate commercial-property quote turnaround from a six-day baseline toward a 24-hour response while maintaining underwriting controls. The product bet is AI-assisted document extraction and broker spreadsheet normalisation, paired with visible risk referrals and human underwriter decisions.

## Included
- Manager dashboard with queue ageing and a provisional Safe 24-Hour Quote Rate
- Underwriting submission queue prioritised by referral and elapsed time
- Submission workbench with extracted fields, source references, confidence, claims context, decision capture and audit events
- Local intake for PDF, Excel, CSV and image attachments
- Baseline PDF text extraction and spreadsheet-header normalisation
- PRD-aligned evaluation target scorecard
- CSV event/audit export

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Prototype boundaries
The source case repository contains design documents, not production models or datasets. This app uses synthetic examples and baseline parsers. It does not connect to an insurer rating engine, claims platform, catastrophe model or hosted OCR/LLM provider. It does not approve, decline or price policies, nor tag photo hazards. Underwriters retain all decisions.

See `app.py` for implementation and configuration.
