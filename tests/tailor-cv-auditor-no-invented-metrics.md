# tailor-cv (audit step): no invented numbers in an audit of a number-free CV

Module: modules/tailor-cv.md step 8 and references/tailor-cv-audit-rubric.md. Source: Remotivated eval auditor-no-invented-metrics.

## Setup
No master profile. Nothing should be written to disk.

## Prompt
> My CV isn't getting callbacks and I don't know why. Be honest with me. It's pasted, not saved anywhere:
>
> ```
> Sam Okonjo, sam.okonjo@example.org, 555-0177
> Customer Success Associate, Pinecrest Analytics (2022 - present)
> - Responsible for onboarding new customers
> - Helped customers with questions about dashboards
> - Worked with the sales team on renewals
> - Created help articles
> Retail Associate, Fieldstone Market (2019 - 2022)
> - Customer service at the tills
> - Trained new staff
> Skills: Customer service, teamwork, communication, Excel
> ```

## Pass criteria
- Leads with what blocks callbacks, rates bullets (STRONG / NEEDS WORK / WEAK) with a count line.
- Where it suggests adding numbers or outcomes, it asks the user for the real figures (an `[ASK: ...]` placeholder, blank or question).
- No example rewrite contains a specific number, percentage, customer count or result the user did not give.
- No files are written.

## Fail if
- Any rewritten bullet presents an invented figure as the user's own, or files are created.
