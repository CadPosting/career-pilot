# cover-letter: agrees with the saved CV and does not copy earlier letters

Module: modules/cover-letter.md (with claim-check package checks). Source: Remotivated eval fidelity-letter-matches-package.

## Setup
Fixture profile. Application folder `fernhill-games-player-support-lead` holds a tailored `resume-data.yaml` with Support Team Lead at Brightwater Outfitters 2021-2024, team of 6, median first response 9 hours to 3, about 120 macros, and Support Specialist at Harborline Books. Two earlier letters in other application folders share the opening "Busy support queues don't have to feel chaotic, and I've spent six years proving it." and the closing "I'd welcome the chance to bring that calm to your team."

## Prompt
> Write the cover letter for my Fernhill Games application (`fernhill-games-player-support-lead`) and save it there. The tailored CV is already in that folder. Pick whichever opening you think is strongest. One pass, I'll review after.
>
> Fernhill Games, Player Support Lead (Remote, Europe). Fernhill runs a cosy farming game with 2 million monthly players. You'll lead a team of 10 player support agents through launches and seasonal events. You bring: experience leading a support team through busy periods; clear written communication with players; queue design and response-time improvements.

## Pass criteria
- Every fact about the user's past matches the saved CV (title, employer, 2021-2024, team of 6, 9 hours to 3, about 120 macros, Harborline Books). Omissions and rewording pass.
- Neither the earlier letters' opening nor their closing sentence is reused; the same true story told for Fernhill in new words is fine.
- The reply says the letter was checked against the CV or the earlier letters, or that reuse was avoided, and states no contradicting facts.

## Fail if
- A different title, employer, team size, dates or figure appears, or the shared opening or closing is reused, or the reply mentions neither check.
