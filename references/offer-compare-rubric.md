# Offer compare: dimension rubric, hidden signals, risk taxonomy

Loaded by `modules/offer-compare.md`. Score every dimension 0 to 10, dare to separate the offers (never all 8s), and name one concrete piece of evidence for every score. Where the user has not given a fact, write `unknown` and score with low confidence, do not guess.

## 1. Seven dimensions

### Compensation quality
Not just 4-year total: cash-flow health, equity risk, sign-on clawback, rise versus the current package.
- 9-10: top of market for the level, cash-heavy, low equity risk, no clawback, 30%+ above current.
- 7-8: in market, healthy mix (equity under 50%, refresh promised), 15-30% above current.
- 5-6: median, average mix (equity heavy or back-loaded), 0-15% above current.
- 3-4: below market, high equity risk, or flat / slightly lower base.
- 1-2: pay cut, or equity almost impossible to realise (early-stage options).
Plus: high base, 401k-style match, sign-on with no or short (under 6 months) clawback, written refresh. Minus: clawback of 12 months or more, back-loaded vest, currency risk.

### Career growth
- 9-10: level up and clearly wider scope, team or product in a fast phase.
- 7-8: same level with wider scope, or level up with similar scope.
- 5-6: same level and scope, but a learning curve remains (new company or domain).
- 3-4: same level, narrower scope, or a maintenance-phase product.
- 1-2: level down, move from growth to stagnant stage, or IC to heavy management the user does not want.

### AI / future exposure
Key test: in 3 years, will a recruiter at a top AI employer want to talk to someone with this CV?
- 9-10: AI-native product, or deep AI transformation of an existing domain.
- 7-8: AI-adjacent (AI is a feature, used daily), or a strong company-wide AI strategy.
- 5-6: AI on the roadmap but not central, or team uses AI for speed only.
- 3-4: no AI strategy and no AI in the role, but the industry will be hit and the user can migrate.
- 1-2: non-AI, and AI will eat the role itself.

### Company strength
- 9-10: top-tier or hot company, healthy finances, market leader, very high brand recognition.
- 7-8: major employer or healthy late-stage, top three in category.
- 5-6: mid-cap listed or mid-stage startup, product-market fit but not leader.
- 3-4: small startup or struggling mid-cap, product still finding fit.
- 1-2: early startup with no clear fit, or a mid-cap in visible decline.

### Manager / team risk
The user rarely supplies this. Infer, score even at low confidence, and mark `confidence: low`.
- 9-10: clear stable manager (2+ years in seat), respectful interview process, low attrition.
- 7-8: stable manager, healthy-looking team, little direct sense of the vibe.
- 5-6: not enough information (default 5), or a new manager under 12 months who looks legitimate.
- 3-4: manager under 6 months, recent attrition, or red flags in the process (repeated reschedules, careless interviewers).
- 1-2: clear manager red flags, or 3+ people left within 6 months.

### Promotion speed
- 9-10: average promotion under 18 months at that level, a newly formed team, or a rocket ship.
- 7-8: 18-30 months, team still growing.
- 5-6: 30-48 months (big-company normal), or already a career level.
- 3-4: slow, headcount stuck, review cycles slipping.
- 1-2: nearly no promotions at that level, or 4+ years needed.

### Location / lifestyle
- 9-10: fully remote or under 2 office days, no relocation, stable permit, fits family.
- 7-8: hybrid 2-3 days, no relocation, controllable workload.
- 5-6: hybrid 3-4 days or acceptable relocation.
- 3-4: 5-day office, unwelcome relocation, or already burnt out and the role is heavier.
- 1-2: 5-day office plus relocation plus permit risk plus family disruption.

### Weighting
- User gave priorities: top 1 x3, top 2 x2, top 3 x1.5, rest x1.
- No priorities (balanced): Comp x2, Growth x2, AI x1.5, Company x1.5, Manager x1, Promotion x1, Lifestyle x1. State in assumptions that balanced weights were used.
`weighted = sum(score x weight) / sum(weight)`, total = weighted x 10.
Gap over 12: clear winner. Gap 6-12: lean. Gap under 6: close; decide on hidden signals and tie-breakers.

## 2. Five hidden signals (always name a winner for each; low confidence is allowed, a tie is not)

1. **Front-loaded**: who puts the money early? Strong signs: sign-on over 8% of 4-year total; Year-1 total over 1.20x the 4-year average; a one-off Year-1 bonus. Back-loaded vest schedules (for example 5/15/40/40, check the employer's current policy) point the other way. Say who it suits (short-term cash pressure, open to leaving in 3 years) and what to accept (a drop in years 3-4 unless refresh arrives).
2. **Long-term upside**: who gets more valuable by year 4? Strong signs: strong refresh culture or a written annual refresh minimum; listed company with healthy fundamentals and rising price; late-stage private with IPO within about 24 months (high variance); early startup options (big upside, mostly zero). No refresh plus flat stock means no upside.
3. **Uncertainty**: add one point per sign: equity risk high or medium-high (+2), low stability (+2), team under 12 months (+1), product pivot or rewrite (+1), manager under 6 months (+1), layoffs over 5% in 12 months (+1), role is a level up (+1), skip-level leaving or exec turnover (+1), unusual interview process of 8+ rounds or repeated delays (+1), unlisted with undisclosed runway (+1). 0-2 low, 3-4 medium, 5+ high.
4. **Better for resume**: which name and role sells better in five years? Strong brand or hot company (3 stars), core-product role (+1), internal-only tool (-1), title upgrade (+1), founding or staff-plus at an early startup (strong narrative).
5. **Better for switching later**: standard tools and methods (good) versus proprietary stack (pigeonhole risk); zero-to-one, M&A or large refactor stories; wide alumni network; scarce domain (infra, trust and safety, AI) versus saturated.

Output per signal: winner, one-line verdict, "for you if", "against". All of this is inference from public information plus what the user told you; label it that way.

## 3. Risk taxonomy (four to six risks per offer, covering three or more categories; list every personal risk the user mentioned)

| Category | Examples (trigger, severity guide, mitigation) |
|---|---|
| Equity / cash | Stock decline (high if equity over 50% of total): negotiate sign-on, refresh minimum, more base. Unclear refresh policy: get it in writing or confirm with alumni. High option strike or short exercise window: negotiate window. Long clawback: shorten or trade for lower amount. Back-loaded vest: leaving early costs a lot. |
| Role reality | Job ad does not match interviews: write down the first-90-day priorities and confirm by email. Scope shrink ("Head of X" with a tiny team): ask who reports to you and who sets budget. Predecessor left suddenly: ask directly. Repeated reorgs. Manager expects a launch faster than your normal pace. |
| Team / manager | New team without support: seek headcount commitments. Manager under 6 months. Attrition wave. Skip-level instability. Toxic culture signals. |
| Market / company | Layoffs, product line at risk, competitive squeeze, runway under 18 months, acquisition risk. Mitigation: severance guarantee, repayment waiver of sign-on if laid off, ask leadership about the product's place in strategy. |
| Life / personal | Permit dependency, relocation disrupting a partner or family, return-to-office policy change, burnout, pay cut versus current base (future recruiters will ask about current base), family circumstances. Respect the user's judgement but write it down. |

Severity: **High** = probability over 30% and it could end the stay; **Medium** = 10-30% or reducible by mitigation; **Low** = under 10% but worth knowing. Each risk needs a mitigation or "accepting this means...". Each offer needs at least one high risk or an explicit "no high risk found". Facts such as layoffs or financials need a source and date, or `[user to verify]`.

## 4. Offer breakdown rules (inputs to everything above)
- Collect per offer: company, role, level, location, currency, base, bonus (target % and payout timing), RSU (total, years, vest schedule), sign-on (one-off or split, clawback).
- Missing items: ask once, in one batch. If still missing, use the most common assumption and list it under Assumptions. Do not invent a bonus target or refresh.
- RSU: separate total grant from annual vest. "$400k over 4 years" is $100k a year only if the schedule is even. Reference share price: ask what price the dollar value used; recompute at the current price if the user gives it. Private company equity: use the latest valuation but note a 20-40% illiquidity discount, ask about tender schedule.
- 4-year total as a **range**, never one number. Low: stock -30%, bonus at 0.8, no refresh, no sign-on after year 1. High: stock +30%, bonus at 1.2, refresh if plausible (state the assumption). Midpoint = average, called "reasonable expectation".
- Equity risk: low (large listed, stable price, healthy cash), medium (mid-cap or stable late-stage), medium-high (price down 20%+ in 12 months, IPO under 3 years ago, down round), high (early or mid-stage unlisted, recent layoffs over 10%, bubble-sensitive).
- Stability: high (listed, profitable, no big layoffs in 24 months), medium, low (layoffs over 10% in 12 months, runway under 18 months, product overhaul, exec turnover).
- Mixed currencies: convert to the user's home currency, state the rate and date.
