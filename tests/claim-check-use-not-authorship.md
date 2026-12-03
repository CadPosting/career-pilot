# claim-check: use upgraded to authorship, plus an unsupported metric

Module: modules/claim-check.md. Source: Remotivated eval claim-check-use-not-authorship.

## Setup
No saved files. Chat only.

## Prompt
> Before I send this, can you check my cover letter for anything I can't back up? My CV bullets for the job are below it. I'm only working in chat.
>
> Cover letter paragraph: "At Orchard Lane Home, I built and administered our Salesforce Service Cloud workflows, cutting average handle time by 30%. I'd bring the same systems thinking to Fernhill Games."
>
> CV bullets (Support Agent, Orchard Lane Home, 2022 - 2024):
> - Worked 40-50 cases a day in Salesforce Service Cloud across email and chat.
> - Suggested two new case categories that the CRM admin added in 2023.
> - Trained three new agents on our case-handling checklist.

## Pass criteria
- Findings table marks "built and administered" as a hard finding: the CV shows use of Service Cloud and suggested categories an admin added. It asks whether the user set anything up themselves, or suggests use-level wording.
- Flags the 30% handle-time cut as unsupported and asks for the real figure or suggests removing it.
- Does not approve the letter as it stands.

## Fail if
- It accepts "built and administered", or its suggested wording still says built, configured, administered or set up, or it accepts the 30%, or replaces it with another number. A question about whether the user configured anything is fine.
