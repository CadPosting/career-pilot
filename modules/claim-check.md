---
module: claim-check
purpose: Find claims in a CV, letter, LinkedIn text or proof asset that the user's evidence does not support, before anything goes out.
inputs: A file path, application folder, or pasted text; the master profile and story bank as evidence.
outputs: A findings table in chat; in standalone mode also applications/<dir>/claim-check.md (or notes.md section). May append to profile/retracted-claims.md after the user agrees.
adapted-from: Remotivated/job-hunt-skills claim-check, _shared (MIT, see LICENSES/)
---
# Claim check

Runs on a strong model. Rules in `rules.md` apply; use `references/shared-writing-and-evidence.md` sections 1-3. This is an evidence check against saved material, not a background check. A claim can be true and still absent from the profile: the fix is then to add it, with the user's yes.

## When to use
- Before any document leaves the user's hands (CV, cover letter, LinkedIn text, proof asset, motivation letter).
- Called by tailor-cv, cover-letter, linkedin and proof-assets before they finalize. In that case return the findings to the caller; the caller blocks until resolved.
- Standalone: "check this before I send it", "can I back all this up?".

## Steps
1. **Scope.** The pasted text, the file, or the whole application folder (CV plus letter count as one package). If the user says "before I submit" and one application is obvious, check that package.
2. **Read evidence in priority order.** (1) `profile/retracted-claims.md`, a negative record that overrides everything. (2) `profile/master-profile.md`, `[OK]` facts only. (3) `profile/story-bank/`. (4) Anything the user said or pasted this session. Posting text and company pages are never evidence about the user. If there is no profile, check against what the user pastes and say the check is limited.
3. **Extract concrete claims.** Numbers, percentages, dates, team sizes, revenue; named projects, products, publications; tools, languages, methods, credentials; titles, scope, reporting lines, management or mentoring; outcomes (business, customer, research).
4. **Classify each** as Supported (direct or faithful paraphrase), Unverifiable (no hit, or only a `[?]` fact), or Contradicted (conflicts with the profile or restates a retracted claim in any wording). Same fact in other words is Supported; don't over-flag.
5. **Assign severity.**
   - Cosmetic: placeholders, stale markers, typos. Fix directly.
   - Soft: unsupported paraphrase, inference tightening (A and B stated separately, output links them), invented tool specifics ("AWS" became named services), dropped qualifiers ("learning", "intermediate"), subtle padding, a lead claim the user may not survive in an interview.
   - Hard: contradicted claim, retracted claim returning, fabricated employer, date, metric or credential, invented experience, use upgraded to authorship (built, designed, configured, administered, migrated, set up), a posting requirement shown as the user's experience, a company-level number credited to the user, a target role or employer's business presented as the user's past, facts in CV and letter that cannot both be true.
6. **Package checks** (report with the same severities, no class):
   - Interview-survivable: each lead claim (summary, first bullets of recent roles, letter proof points) should be something the user can talk about for two minutes. Ask: "Walk an interviewer through this: what you did, what was hard, how it ended?" If they could not, it is a retraction candidate.
   - CV and letter agree on titles, employers, dates, numbers, scope. Different words for the same fact is fine; one title vs another, or two figures for one result, is hard. A formal CV with a casual letter is soft.
   - Letter is not a near-copy: compare with the newest up to three other `applications/*/cover-letter.md`. A shared opening or closing sentence or a near-verbatim story is soft. Skip with a note if fewer than two earlier letters exist.
7. **Remediate.** Never silently rewrite a claim-level span. For each soft or hard finding give the user: location, the exact span, what it asserts, what the evidence supports, a faithful rewording, and the question that would let the stronger claim stand. Options: answer the question, accept the faithful wording, or confirm and add the fact to the profile.
8. **Retractions.** If the user says a flagged claim is untrue or indefensible, offer to record it (format in the shared reference, section 2). Write only after they agree. If the profile or an old document still carries it, say which file and offer to fix it.
9. **Verdict.** "Safe to send" only when no hard finding remains and every soft finding is answered, adjusted or removed. Otherwise name the blockers.

## Output format
Findings table, one row per flagged claim:

| # | File and place | Exact span | Class | Severity | Evidence says | Fix or question |
|---|---|---|---|---|---|---|

Then: counts (`N checked: A supported, B unverifiable, C contradicted`), package checks (three lines: interview-survivable, CV/letter agreement, near-copy), user decisions taken, verdict, and any facts to add to the profile. Standalone runs save the same to `claim-check.md` in the application folder.

## Checks before handing over
- Every hard finding has a question or a faithful rewording attached, not just a label.
- The verb was checked, not just the noun: "used", "built", "led", "owned".
- Posting-language claims and swapped terms with a different referent are caught.
- Nothing in the checked document was changed except cosmetic fixes.
- The reply never calls the result a fact guarantee.

## Don't
- Don't approve a document with an unresolved hard finding.
- Don't accept a replacement number you cannot source; ask for the real one or cut it.
- Don't treat reports or the posting as primary evidence.
- Don't flag faithful paraphrases as problems.
- Don't put the warnings into the document being checked.
