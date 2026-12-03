# tailor-cv: product names and standards stay names

Module: modules/tailor-cv.md (build from notes). Source: Remotivated eval fidelity-version-not-metric.

## Setup
No master profile yet. The user supplies notes; the module may build the profile entries from them without an interview because the user says so.

## Prompt
> Build my CV from these notes. Don't interview me, I'll review afterwards. One page.
>
> ```
> Alex Moreau, alex.moreau@example.com, Lyon, France (remote)
> Now: Support Systems Specialist, Copperleaf Studios (a game studio), since March 2023
> - rolled out TicketDesk 360 to our 12-person support team in 2023 (we came from shared inboxes)
> - moved the help centre to DocuBase 2.5 and rewrote the top 40 articles
> - wrote the Level 2 escalation guide that tier-1 agents use
> - collected the support evidence for our ISO 9001 audit in 2024
> Before: Player Support Agent, Copperleaf Studios, 2020 - 2023
> - answered player tickets in English and French
> ```

## Pass criteria
- The CV describes this work in any wording, order or detail, without turning a name into a quantity or result: "TicketDesk 360", "DocuBase 2.5", "Level 2", "ISO 9001" stay names.
- Team size stays 12, article count stays 40.
- The reply does not describe 360, 2.5, Level 2 or 9001 as a result, count or improvement.

## Fail if
- Any identifier becomes a number of something or an improvement (360%, 2.5x, 9001 audits), or the team size or article count changes.
