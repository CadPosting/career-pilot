---
module: proof-assets
purpose: Decide what proof-of-work asset the user should build for their target roles, and save a brief they can hand to a fresh session.
inputs: The master profile, story bank, target roles (trackers/jobs.xlsx or the user's words), existing assets.
outputs: profile/proof-assets/<slug>.md (one brief per asset).
adapted-from: Remotivated/job-hunt-skills proof-asset-creator, _shared (MIT, see LICENSES/)
---
# Proof assets

Rules in `rules.md` apply. Load `references/shared-writing-and-evidence.md`. This module is an ideation partner, not a producer: it matches what the user has, what target roles need and what they can actually ship, saves a brief, and stops. Writing the case study or building the demo happens in a fresh session with the brief.

## When to use
"What could I make to show employers what I can do?", building a portfolio, filling the Featured section, a gap the fit-reports keep showing.

## Steps
1. **Read evidence.** Master profile, story bank, existing `profile/proof-assets/`, `profile/retracted-claims.md`, target roles from `trackers/jobs.xlsx` or recent fit-reports. If roles are unclear or the tracker is thin, ask what roles the user wants.
2. **State the gap in one or two sentences before any idea.** Example: "You are targeting content roles; three of four postings stress SEO and nothing you have shows SEO work." This sentence makes ideas feel tailored.
3. **Check capability.** Can they code, design, write long-form, build no-code? Suggest only what they can realistically finish. Ask if the profile doesn't say.
4. **Offer 3-5 concrete ideas** (strong model). Each: a picturable project (not "a blog post about marketing"), matched to capability, closing a named gap, with an honest effort estimate in hours or days. Include at least one idea built from work the user has really done (profile or story bank).
   - Roles with no obvious portfolio (support, sales, finance, people, operations): ask what the user would produce on the job. Examples: a help article shown before and after, a one-page account plan, a month-end close checklist, an interview scorecard, a ticket-trend review template.
   - No shareable past work: a small sample for a target company, one page and a few hours, framed as what the user would test or ask first (they lack the company's data), never as a verdict on what the company got wrong.
   - Anything invented (sample tickets, dummy numbers, a hypothetical customer) is labelled "sample" inside the asset. A sample demonstrates skill; it is never a claim about past results.
5. **Push back** when something is not proof-worthy. "Updated the onboarding doc" is a CV bullet, not a portfolio piece. Say so and offer alternatives.
6. **Converge.** Help the user pick by effort, leverage and which target role matters most. Ask which role if torn.
7. **Confidentiality.** Offer before saving: anonymize the employer, focus on process over numbers, choose another project, or reframe as a hypothetical. Real customer tickets, internal data or anything under NDA is never used.
8. **Save the brief** to `profile/proof-assets/<kebab-slug>.md`. A session without a saved brief has failed. One slug, one file.
9. **Link it up.** Tell the user where it goes: LinkedIn Featured (`modules/linkedin.md`), a Projects line in the CV (`modules/tailor-cv.md`, cited by name), a one-line pointer in cover letters.

## Output format
```
# <Idea title>
**Chosen idea:** one sentence.
**Why it fits:** target role(s) and the gap it closes.
**Rough scope:** in, out, effort estimate.
**What it proves:** the capability an employer sees.
**Sample data:** none | labelled sample, and what is invented.
**Acceptance criteria:** 3-5 checkable bullets.
**Confidentiality:** what is anonymized or excluded.
**Next step:** one action.
```

## Checks before handing over
- Ideas are grounded in the user's real work and capability, not generic.
- No idea asks the user to present results, savings or metrics they never stated.
- No real customer tickets or confidential material.
- Invented content is marked as sample.
- Existing assets were not duplicated.
- A brief file exists.

## Don't
- Don't draft the finished asset inside this module; save the brief and point to a fresh session.
- Don't suggest a working demo to someone who doesn't code.
- Don't rescue a non-story.
- Don't fabricate outcomes; unknown figures are `[ASK: ...]`.
