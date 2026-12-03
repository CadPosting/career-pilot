---
module: academic-apps
purpose: Masters/PhD and scholarship search, verification, faculty targeting and application documents (CV, SOP, research statement, professor emails).
inputs: target degree/field, regions, intake, funding needs, the master profile
outputs: $CAREER_PILOT_DATA/trackers/masters.xlsx, scholarships.xlsx, faculty.xlsx, shortlist.md, applications/<date>-<university>-<programme>/
adapted-from: original to career-pilot (built from a real masters search); shares steps with tailor-cv, cover-letter, company-research, interview-prep
---
# Academic applications (masters, PhD, scholarships)

## When to use
"find masters programmes", "scholarships for me", "is X worth applying to", "write my SOP / motivation letter / research statement", "email a professor", "make a shortlist", "check these deadlines".

## How it relates to the job modules
| Academic task | Reuses |
|---|---|
| Academic CV | `tailor-cv` (research, publications, projects first; 2 pages is normal) |
| SOP / motivation letter | `cover-letter` structure + the SOP rules below |
| Programme / lab research | `company-research` habits (official sources, red flags) |
| Admission or scholarship interview | `interview-prep` + `story-bank` |
| Fit verdict | `opportunity-evaluator`, with the three questions below |

## Steps

### 1. Applicant profile (once)
Read `profile/master-profile.md`. Confirm, and store in `profile/applicant.md`: citizenship, current residence and permit, degree and graduation date, GPA **with its scale** (and % if the transcript shows it), language test status (IELTS/TOEFL or medium-of-instruction letter), research topic in one line, target fields, regions, intake (e.g. Fall 2027), funding need (full / tuition only / any), hard constraints (city, budget, family). Never infer nationality or GPA: ask. Country-specific rules the user collects (permits, local exams such as ALES/GRE, local scholarship portals) go in `profile/country-notes.md`, with source URL and date checked.

### 2. Collect leads (cheap model, parallel subagents)
Sources, in trust order: official programme/scholarship pages > university databases (DAAD, Study.eu, Erasmus Mundus catalogue, national portals) > friends' notes > social media.
- Social media leads (optional): reels/posts transcribed with a tool such as reelrecon go into `trackers/leads.csv` with columns `ship_name, country, level, field, funding_covers, eligibility_notes, deadline_claimed, official_link, notes`. Missing values: `unknown`. Every social lead is `unverified` until step 3 confirms it on an official page.
- One row per **programme + intake** and one row per **scholarship**. Link them with IDs.

### 3. Verify every row (strong model or second reviewer)
For each row, fetch the official page and fill: deadline(s), cycle (`2027` or `prev-cycle` if the new call isn't out), requirements, fees, what the funding covers, official link, date checked, status `confirmed | corrected | disputed | could-not-verify | not-reviewed`.
Answer **three separate questions**, never merged:
1. **Can you apply?** academic eligibility (GPA cutoffs on the user's scale, degree field, language proof, nationality/residence category).
2. **Does the money cover you?** tuition vs stipend vs living costs; partial funding is a gap, say how big.
3. **How hard is selection?** competition, quotas, number of awards.
Keep **funding deadline** and **admission deadline** as separate columns. Some programmes have both, weeks apart.

### 4. Second reviewer (optional, recommended for >20 rows)
1. Export unreviewed rows in batches of ~30 to `trackers/review-batches/B##-claims.csv` with four empty columns: `review_status, review_corrected_value, review_source, review_notes`.
2. Hand the batch to a second agent or model (Codex, another Claude session, Gemini) with: "Check every claim against the official source. Fill the four columns. `review_corrected_value` uses `field=value; field=value`. Don't change other columns."
3. Merge straight into the tracker: `python3 scripts/merge_review.py trackers/masters.xlsx trackers/review-batches/B##-claims.csv --sheet <sheet>`. Corrections replace fields, the originals are kept in `original_values` (JSON), and a `.bak` copy is saved first.
4. Tidy it: `python3 scripts/tidy_xlsx.py trackers/masters.xlsx`. If the user already has their own tracker builder, use theirs instead (config wins).

### 5. Trackers
Columns are in `schema/trackers.md`. Rules: newest-verified and nearest-closing first; a `Decision (yours)` column only the user fills; both checks side by side; compact layout (tidy_xlsx.py after every write). Sheets by region if the list is long.

### 6. Shortlist
Write `shortlist.md`: tiers (substantial funding + eligible; tuition-free; safety), each row with funding deadline, admission deadline, covers, eligibility notes, review status. Lead with "what changed since last time". Everything in it must trace to a tracker row.

### 7. Faculty targeting (thesis masters, RA/TA, PhD)
Build `trackers/faculty.xlsx` (columns in schema). For each person: title, department, research areas, one recent relevant paper (title + year + link), match strength + reason against the user's topic, profile URL, **email only if published on an official page**. Never guess an email. Exclude anyone the user lists as excluded (e.g. their current advisor). Never contact anyone: drafts only.

### 8. Documents
- **SOP / motivation letter** (strong model). Structure: the research question that drives you → evidence you can do it (projects, papers, results, from the master profile only) → why this programme and these 1–3 faculty (specific, verified) → what you'll do after. 800–1000 words unless the programme says otherwise. Obey the programme's own prompt and limit first.
- **Research statement / proposal**: problem, gap, method, feasibility with the resources you have, expected output.
- **Professor email**: subject names the topic; 120–180 words; one paper of theirs you actually read and why it connects; one line on your matching work; one clear ask (supervision / RA position / a short call); CV attached. Draft only.
- Then run `claim-check` on every document, and humanize (rules.md §6).

### 9. Deadline view
On request, list everything closing in the next N weeks from the trackers, funding and admission separately, with what's still missing for each (test score, reference letters, transcript translation, documents).

## Output format
Trackers as xlsx (schema/trackers.md). Shortlist and documents as markdown in the paths above. Per application folder: `programme.md`, `sop.md`, `cv.pdf`, `emails.md`, `checklist.md`.

## Checks before handing over
- Every date, fee and requirement has an official URL and a checked date; old cycles are labelled `prev-cycle`.
- The three questions are answered separately for every Tier 1 row.
- No invented emails, GPAs, scores, publications or awards. Under-review papers say "under review" or "under submission".
- The user's exclusions and constraints are applied.

## Don't
- Don't rule someone out on an assumption (e.g. "Turkish degree doesn't count"): mark `unknown` and say what to check.
- Don't write scholarship amounts or deadlines from memory.
- Don't submit, register, pay or email.
