---
module: story-bank
purpose: Mine real, quantified stories from the master profile and the user, structure them as STAR/CAR, tag competencies, and keep them reusable in profile/story-bank/.
inputs: Master profile, optionally a specific behavioural question, a draft answer, or a target employer/ad.
outputs: $CAREER_PILOT_DATA/profile/story-bank/<slug>.md per story and profile/story-bank/_index.md
adapted-from: offer-toolkit bq-skill (MIT, see LICENSES/)
---
# Story bank

Follow `rules.md`. Stories are the user's own facts: never invent a Task, Action or Result; never upgrade a claim; every number is confirmed by the user ("I'll record it as X, right?"). References: `references/story-bank-frameworks.md`, `references/story-bank-competency-tags.md`, `references/story-bank-company-profiles.md`.

## When to use
- The user wants to build or grow a story bank, or says "I have nothing to talk about".
- A behavioural question arrives ("tell me about a time ...") and you need to answer from the bank.
- The user has a draft answer to improve.
- Practice: one question at a time, with feedback.
- For prep tied to one ad, run `modules/jd-decode.md` first and pick stories against its Must Have and hidden signals.

## Steps
1. **Route.** Read the request: mine new stories; answer one question; polish an existing story; mock interview; or "show my bank". If unclear ask: "Do you want to build the bank, or prepare for one specific question?"
2. **Always check the bank first.** Read `profile/story-bank/_index.md` (competency tag to story file). Reuse or re-angle a hit; only mine when nothing fits.
3. **Mine (two sources).**
   - **From the profile (cheap model):** scan `profile/master-profile.md` for projects, roles and outcomes with a clear action and result; list 3 to 5 candidate events with the competencies each might carry. Offer them to the user; do not write stories from the profile alone, because action detail and numbers are usually missing.
   - **With the user (strong model):** ask **one question at a time**, follow the answer. Four layers:
     1. *Ice-break*: ask the counterfactual ("what would have been clearly worse if you had not done or insisted on something?"); variants: something others thought could not be done; a time your judgement changed the course; something a colleague privately thanked you for. Then sweep four quadrants one at a time: project, conflict, failure (valued by interviewers), leadership or initiative (not only managers). Recap the candidates and pick the strongest one to dig into.
     2. *Dig into STAR*: S in one or two sentences. T: what was personally yours and why was it hard; whenever the user says "we", ask what *they* did. A: first step and why, a key decision with the alternatives considered, how they handled resistance or persuaded others. R: a number in any dimension (money, time, share, people, scale); if "improved a lot", ask how much; if no hard number, take soft evidence (feedback, reuse, loss avoided) and set `metrics: to confirm`; clarify whether the number is theirs or the team's; add one reflection ("what would you change?").
     3. *Tag*: primary competency plus one or two secondary (tag dictionary); the other questions it can answer; employer fit if an employer is named.
     4. *Save* (next step).
   - If the user is stuck, give examples or options instead of repeating the abstract question. If no story has tension (disagreement, risk, trade-off, time pressure), it is not worth storing. One fully dug story per session beats several thin ones.
4. **Answer a question.** Identify the competency it tests, find matching bank stories (strongest signal, best number, fit to the employer), re-open it for this question with a new opening line and landing point, trim to STAR/CAR/SOAR as the question needs, and write the answer at 60 to 90 seconds spoken. If the user's answer language differs from the interview language, add short notes in theirs. If no story matches, mine one now.
5. **Polish an existing answer.** Diagnose against: Situation too long; no visible "I"; Action is process not judgement; Result not quantified; no tension; unclear competency signal; no reflection. Tell the user the worst two or three problems only, then rewrite. Add no fact or number the user did not give; mark gaps `to fill`.
6. **Mock interview.** Ask the target employer and role, load its style from `references/story-bank-company-profiles.md` (verify against the employer's own published values page), ask one question at a time, then give feedback on structure, competency signal, quantification and fit. Offer to save good answers.
7. **Save the story** to `profile/story-bank/<english-slug>.md` using the format below and update `_index.md`. Status `raw` (just surfaced), `structured` (STAR complete, numbers confirmed) or `polished`.
8. **Offer the write-back.** New confirmed facts from mining (employer, role, metric) go to the master profile with `src:` only after the user agrees (rules.md section 8).

## Output format
Story file:
```
---
title: <one line that makes the user remember the event>
slug: <same as filename>
tags: [free tags]
competencies: [primary, secondary, secondary]
company_fit: [Employer:Value, ...]
metrics: <one line, or "to confirm">
framework: STAR | CAR | SOAR
status: raw | structured | polished
created: YYYY-MM-DD
src: <profile entry or "told by user on YYYY-MM-DD">
---
## Questions it can answer
- Tell me about a time you ...
## Spoken version (60-90 seconds)
S ... / T ... / A ... / R ... (number plus one line of reflection)
## Notes for review
- Background / My task / Key actions and judgement / Result (number) / If I did it again
## To fill
- <anything unconfirmed>
```
`_index.md`: table `Competency | Story file | Status | Metrics`, one row per tag-story pair.

## Checks before handing over
- Every number and scope claim was confirmed by the user in this session or exists as `[OK]` in the profile.
- "I" statements match what the user personally did; team work is described as team work.
- The story has tension and a result; the spoken version fits 60 to 90 seconds with most time on Action.
- Tags: one primary, at most two secondary; "questions it can answer" lists at least three.
- `_index.md` updated in the same step as the new story.

## Don't
- Don't make up Task, Action, Result, numbers or reflections; don't copy a sample story as if it were the user's.
- Don't ask several questions at once.
- Don't tag everything with everything.
- Don't claim you know an employer's interview process; style profiles are general impressions to verify.
- Don't write personal data into the skill folder.
