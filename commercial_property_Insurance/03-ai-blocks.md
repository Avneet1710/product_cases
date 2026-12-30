# AI blocks

The model types are a proposed design and have not been tested.

## Classify files
Sorts each attachment so it reaches the right reader. Uses a document classifier. Unknown types go to a person.

## Extract fields
Reads address, value, occupancy, construction and year built. Uses layout parsing with an LLM. Low-confidence values are flagged with their source page.

## Map columns
Turns each broker's headers into one schema and keeps the original. Uses an LLM matching to a fixed field list. Unmapped columns are shown.

## Recommend (stage 3)
Drafts advice from property data, claims and guidelines, with reasons. Uses an LLM with guideline retrieval. The underwriter accepts or changes it. Mandatory referrals apply whatever it says.

## Plain rules
Missing and conflicting fields, mandatory referral and approval authority are rules. The existing rating engine sets the price. No model declines a file.

## Release steps (proposed)
Shadow run, then pilot, then live monitoring. A confirmed missed mandatory referral sends affected files back to manual review until fixed.
