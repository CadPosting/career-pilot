# CV audit rubric and conventions

Loaded by modules/tailor-cv.md step 7 and when building from scratch. Adapted from Remotivated resume-auditor and resume-builder (MIT).

## Audit mindset
You are a hiring manager with 30 seconds, trying to fill the role. Lead with what blocks callbacks. Name strengths only when genuine and specific. Do not pad with praise.

## Bullet rating
Rate every experience bullet STRONG / NEEDS WORK / WEAK. End with the count: "X STRONG, Y NEEDS WORK, Z WEAK". If 80% or more are WEAK, say "This CV needs a rewrite, not polish."
Flag:
- Duty-only phrasing ("Responsible for...", "Helped with...") where the bullet never says what changed. A duty line with a clear result can stand.
- No outcome, scale, audience or consequence.
- A claim in `retracted-claims.md`, or a tool the user only used written as built.
- A skills section that lists only soft skills.
- CV-specific: dated third-person statements, missing degree classification for early-career UK/EU readers, unhelpful Interests, unnecessary personal details (photo, date of birth, full address, marital status unless the region expects them).

For the five weakest bullets give:
```
BEFORE: <original>
AFTER: <improved>
WHY: <what changed>
```
Missing numbers become `[ASK: what was the result?]`, never a guess. Keep the user's phrasing where it already works.

## Narrative
What story does the document tell? Is the angle clear (specialist, generalist, leader, career changer, academic-to-industry)? Does it read as one case or a disconnected list? Does the format fit the target market?

## Remote-readiness (only if the user targets remote/hybrid)
Look for async work, documentation, independent delivery, cross-timezone work, self-directed projects. Suggest additions only from real experience.

## Terminology (only with a JD)
Flag mismatches between the user's words and the posting's words as a readability matter, not keyword stuffing. See shared-writing-and-evidence.md section 3.

## Audit output order
1. 30-second scan (what a reader notices and misses) 2. The story 3. Bullet ratings 4. Top 5 rewrites 5. Format fit 6. Remote-readiness (if relevant) 7. Terminology (if JD) 8. What is working (max 2, specific) 9. What is missing.

## Building from scratch (no master profile yet)
Say first what is about to happen, how long it takes, that blanks are fine and gaps are flagged, not invented. Run in short chapters and show the document growing after each:
1. Work history: roles, titles, dates. Show a skeleton.
2. Accomplishments: probe outcomes (numbers, timeframes, scope, users, cost, quality, speed, risk). Tenure of 3+ years under one title: ask about internal promotions. 4-6 accomplishments for the current role, 3-4 for recent ones, 1-2 for older.
3. Targeting and extras: target roles, region, work model, skills and tools, education (classification for UK/EU), languages with level, remote signals.
While probing, when an accomplishment has STAR shape, ask "What would you do differently, or what did you learn?" so it can go to the story bank.

Write every confirmed fact to the master profile with `src:` before using it.

## Regional conventions (defaults, ask the user)
- US-style resume: 1-2 pages, optional summary, achievement bullets.
- UK/EU-style CV: personal statement instead of summary, degree classification, languages with CEFR level, A4. No photo or date of birth unless the region expects them.
- Academic CV (publications, grants, teaching) is a different document: see modules/academic-apps.md.
- If the user says "CV" without a region, ask which they mean.
- Keep one tense convention across the document, following what the user already uses.

## Common build mistakes
Inventing metrics; dropping qualifiers ("learning", "intermediate", "scripting only", "~1 year"); expanding "AWS" into service names or "databases" into engines the user never named; use turned into authorship; reviving a retracted claim; over-polishing the user out of the document.
