---
module: salary-negotiation
purpose: Turn one offer into a negotiation plan: component diagnosis, leverage, order of asks, ready-to-read scripts, pushback rehearsal and a stop-line.
inputs: Offer details, the user's situation (alternatives, deadline, priorities, risk appetite), the user's market data or competing offers.
outputs: $CAREER_PILOT_DATA/applications/<YYYY-MM-DD>-<company>-<role>/negotiation-plan.md (scripts included as drafts)
adapted-from: offer-toolkit salary-negotiation-skill (MIT, see LICENSES/)
---
# Salary negotiation

Follow `rules.md`. Leverage tables, tactics, recruiter replies, script skeletons and the market data method are in `references/salary-negotiation-playbook.md`; load it at step 3.

## When to use
- The user has an offer in hand and wants to negotiate before accepting.
- The recruiter has replied and the user needs the next move.
- Several offers: compare first with `modules/offer-compare.md`, then negotiate the chosen one.

## Steps
1. **Get the offer.** Company, role, level, location, base, equity (total, years, vest curve), sign-on (one-off or split, clawback), bonus (target, guaranteed or not), offer date and the recruiter's deadline (verbal versus written). If only a total is known, ask for the offer letter breakdown; without the split there is nothing to negotiate. If the user gives you a number you cannot check, treat it as theirs and say so.
2. **Ask context, one question at a time:** other offers or interviews and how far along; the real deadline and whether it can move; whether the level feels right (any down-level signal); how much risk of the offer being withdrawn the user accepts; the top two things they value (cash, equity, title, flexibility, work-life). If they say "everything", explain that each ask spends trust and have them pick two.
3. **Market position.** **Model tier: cheap** for data fetching, **strong** for judgement. Following the market data method in the playbook, fetch current figures for the role, level and location this session; record source, URL, date and sample size. Compare each component with the market range. If you cannot find data, write `insufficient data, user to check <source>`; do not quote a band from memory. Where the offer states an equity dollar value, ask which reference price it used and recompute at the current price.
4. **Diagnose and map leverage.** Mark each component LOW / MEDIUM / HIGH with the playbook rules, list the user's strengths, the recruiter's constraints, and three blind spots of the user (for example eagerness showing, a short deadline, a permit window). Compute the overall leverage score and its modality.
5. **Strategy.** Pick the modality (two asks, one focused ask, one small ask, or sign), the order of components, one round or two, call then email, and the justification for each ask (data with source, written competing offer, scope, unvested equity given up). Ranges for every ask, with the number to open at at the top of the range.
6. **Scripts.** Draft in the user's voice (`rules.md` section 6): a phone opening, an email (under 300 words), and answers to the three most likely recruiter replies. Fill every bracket with user-confirmed facts, leave no placeholders in the final text, and never mention a competing offer or current pay the user does not have in writing. Say plainly: after the ask, stop talking.
7. **Rehearse pushback.** Simulate "this is our best offer", "budget is fixed" and "we'll consider other candidates", at least two rounds each, with the recruiter's likely wording and the user's reply. End each with an explicit stop signal. Offer a quick table of other common recruiter lines.
8. **Final recommendation.** What to ask for, what not to push, where to stop (three stop-lines), one-line verdict, and an emergency protocol (offer withdrawn, deadline moved up). A plan without a stop-line is not finished.
9. **Write `negotiation-plan.md`.** Hand over in chat: the verdict, the ask, the first script's opening, and the stop-line. Tell the user: nothing has been sent; they send or say it themselves. When the user returns with the recruiter's reply, update the plan from step 7.

## Output format
`negotiation-plan.md` headings:
1. `# Negotiation plan: <role>, <company>` with date, audience line (the user, then the recruiter for scripts), sources and dates.
2. `## Verdict and stop-lines` (up front).
3. `## Offer diagnosis` (table: Component | Offer | Market range (source, date, n) | Leverage | Note; year-1 and 4-year totals as ranges).
4. `## Leverage map` (my cards / their cards / three blind spots / balance).
5. `## Strategy` (modality, order, timing, justifications, backup asks such as same total with a different mix).
6. `## Scripts` (phone, email, replies; marked DRAFT, not sent).
7. `## Pushback rehearsal` (three scenarios, two rounds each, stop signal).
8. `## Assumptions`.

## Checks before handing over
- Every market number has source, URL, date and sample; none from memory; ranges, not points.
- Each script is complete, readable aloud, and matches the user's real facts; no em dashes or buzzwords; tone courteous (no ultimatum, no "counter offer" in subject lines).
- At least two rounds of pushback are rehearsed and the stop-lines are explicit.
- The plan asks for at most two priorities.
- The user is told nothing was sent.

## Don't
- Don't bluff, exaggerate leverage, or mention an offer or number the user cannot back up.
- Don't guess a pay band from the employer's name.
- Don't send an email, call, or message anyone, or accept or reject on the user's behalf.
- Don't push low-leverage items (for example the bonus percentage) and spend the user's trust.
- Don't promise an outcome; say what is likely and what is not.
- Don't add branding, footers or credits from the source material.
