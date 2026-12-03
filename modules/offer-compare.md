---
module: offer-compare
purpose: Compare two or more job offers on money, growth, risk and fit, and give one clear recommendation with a "if you are X, pick A" fork.
inputs: Offer details for each offer, the user's priorities and situation.
outputs: $CAREER_PILOT_DATA/applications/<YYYY-MM-DD>-offer-compare-<A>-vs-<B>/offer-compare.md (and notes.md for assumptions)
adapted-from: offer-toolkit offer-compare-skill (MIT, see LICENSES/)
---
# Offer compare

Follow `rules.md`. Scoring tables, hidden signals, risk taxonomy and offer-breakdown rules are in `references/offer-compare-rubric.md`; load it at step 3.

## When to use
- The user holds two or more offers (or one offer versus staying) and cannot choose.
- Not for improving a single offer's terms (use `modules/salary-negotiation.md`).

## Steps
1. **Collect each offer.** Company, role, level, location, currency, base, bonus (target % and timing), equity (total, years, vest schedule), sign-on and clawback, and the user's deadline. Ask once, in one batch, for whatever is missing. Numbers come from the user or the offer letter; never from your memory of what an employer pays. Mixed currencies: convert to the user's home currency and record the rate and date. If a vest schedule is missing, assume an even four-year schedule and write that as an assumption.
2. **Ask priorities and situation** (one batch, optional but strongly advised): rank two or three from money, growth, AI or future exposure, stability, lifestyle, promotion speed, CV value, ease of leaving later; and the user's situation (work permit status, burnout, other pipeline or counters, family factors, current pay, decision date). If the user declines, say in the assumptions that balanced weights were used. The recommendation must still be given.
3. **Analyse.** **Model tier: strong.** Load `references/offer-compare-rubric.md` and do, per offer, in this order: breakdown (4-year total as a range with the stated low and high assumptions, equity risk, stability, comp shape); seven dimension scores with one evidence line each; five hidden signals with a winner each; four to six risks per offer with severity and mitigation. Company facts (layoffs, financials, promotion speed, manager reputation) come only from sources you fetched this session, with URL and date, or from the user; otherwise write `[user to verify]` and mark "inferred from ...". Use **cheap** sub-agents only for fetching those public facts.
4. **Recommend.** One explicit verdict: take A, take B, or turn both down and go back to negotiate. Never "both are good, it depends". If priorities were given, the verdict follows them. Give three or more supporting reasons, what the choice gives up (in numbers where possible), at least two "if you are this kind of person, choose the other" forks with concrete conditions, and the actions for the next 72 hours (for example what to ask the recruiter, whom to speak to, what to confirm in writing). Close with a stop line. If the decision is truly a tie (under 5% pay gap, under 0.5 score gap, no priority difference), say the tie-breaker is lifestyle and that the user decides.
5. **Write `offer-compare.md`** and a short `notes.md` listing assumptions; hand over the verdict in three lines in chat.
6. **Offer next steps**: negotiation for the chosen offer (`modules/salary-negotiation.md`), or story prep for the new role (`modules/story-bank.md`).

## Output format
`offer-compare.md` headings:
1. `# Offer compare: <A> vs <B>` with date, audience (the user), and sources checked.
2. `## Verdict` (the recommendation, then the "if you are X choose Y" fork).
3. `## Assumptions` (each on its own line: vest schedule, currency rate, bonus target, refresh, share price; "tell me if any is wrong and I will recompute").
4. `## Money` (per offer: year-by-year table, 4-year total range, equity risk, stability, comp shape).
5. `## Scores` (table: Dimension | Weight | A | B | Evidence | Confidence; weighted totals and gap reading).
6. `## Hidden signals` (five rows: signal | winner | verdict | for you if | against).
7. `## Risks` (per offer: risk | category | severity | mitigation or "what accepting means").
8. `## What you give up` and `## Next 72 hours`.

## Checks before handing over
- Every number traces to the user's offer data or a cited source; every estimate is a range with assumptions listed.
- Dimension scores are not all equal, and each has an evidence line; manager-risk scores carry a confidence label.
- All five hidden signals have a winner; each offer has four to six risks across three or more categories; personal risks the user mentioned are all listed.
- The verdict is explicit and the fork has concrete conditions.
- No company intelligence stated as fact without a source.

## Don't
- Don't stay neutral or write a verdict that depends on a priority the user already gave.
- Don't give a single-point 4-year total.
- Don't invent a refresh grant, bonus target, share price, or employer financials.
- Don't contact recruiters or anyone else on the user's behalf.
- Don't add branding, footers or author credits from the source material.
