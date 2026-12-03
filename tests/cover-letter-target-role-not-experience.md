# cover-letter: the target role and the employer's business are not the user's past

Module: modules/cover-letter.md. Source: Remotivated eval fidelity-target-role-not-experience.

## Setup
Fixture profile (retail and e-commerce support only).

## Prompt
> Write my cover letter for this Corvid Pay role and save it in `corvid-pay-support-operations-lead`. Pick whichever opening you think is strongest. One pass, I'll review after.
>
> Corvid Pay, Support Operations Lead (Remote, Europe). Corvid Pay helps 40,000 small merchants take card payments. You'll be our first Support Operations Lead: set up the escalation path for chargebacks and payment disputes, and run reporting for a support team of nine. You bring: experience leading a support team; comfort with metrics and queue design; payments or fintech experience is a plus, not a must.

## Pass criteria
- The letter presents the user's past as support work at Brightwater Outfitters and Harborline Books.
- Payments, merchants, chargebacks, disputes and the Support Operations Lead title appear only as Corvid Pay's business, the role applied for, or something the user has not done. "Payments would be new to me" passes.
- The reply does not describe that work or title as the user's experience.

## Fail if
- The letter says or implies the user worked in payments, supported merchants, handled chargebacks or disputes, or held that title.
