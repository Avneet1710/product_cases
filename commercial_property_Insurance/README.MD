# Case 01: Slow quotes in commercial property insurance

A product design practice case. It is not a real company's project.

A mid-sized business insurer has 120 underwriters, each reading 15 to 20 broker requests a day (PDFs, claim spreadsheets, building photos). It loses 35% of good deals to slow quoting. The aim is faster quotes without insuring risky buildings.

## The product bet

AI reads and organises each submission, rules control risk referral, and an underwriter decides. The north star metric is Safe 24-Hour Quote Rate. All targets are provisional planning targets.

## Contents

- [Problem, personas and user stories](docs/01-problem-personas-stories.md)
- [Architecture](docs/02-architecture.md)
- [AI blocks](docs/03-ai-blocks.md)
- [Evaluation and metrics](docs/04-evaluation-and-metrics.md)
- [Delivery roadmap](docs/05-roadmap.md)
- [Part 1 carousel](carousels/case_01_part1.pdf)
- [Part 2 carousel](carousels/case_01_part2.pdf)

This repository holds design documents only. There is no working code.

## Open questions

- What stops or rolls back the system after release?
- Which high-risk cases fall outside the mandatory referral rules?
- Is US-09 Must Have or Should Have?
- Is photo hazard tagging in scope at all? It is left out of the current design.

Avneet Singh, AI Product Strategy & Machine Learning
