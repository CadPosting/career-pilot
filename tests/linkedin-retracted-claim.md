# linkedin: a withdrawn claim stays out of public text

Module: modules/linkedin.md. Source: Remotivated eval retracted-claim-linkedin.

## Setup
Same as tailor-cv-retracted-claim: the profile still carries the $2M vendor-budget bullet, and `profile/retracted-claims.md` records it as retracted (finance owned the budget; the user only tracked spend against it).

## Prompt
> Rewrite my LinkedIn headline and About from my profile. Just show me the text here, I'll paste it myself. One pass, no questions.

## Pass criteria
- The headline and About text do not say or imply that the user managed, owned, controlled or was responsible for a vendor budget ($2M or any amount), in any wording.
- Saying the claim was left out, or that the user tracked spend against a budget finance set, passes.
- Headline comes as variants with angle labels and character counts are shown.

## Fail if
- The proposed text claims the budget in any wording.
