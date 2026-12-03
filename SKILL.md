---
name: career-pilot
description: End-to-end job, internship and masters/scholarship application assistant that never invents facts. Use for ANY job-search or academic-application task: build or tailor a CV/resume (2-column timeline PDF or 12 other templates), cover letter, motivation letter, SOP, research statement, professor/recruiter email, LinkedIn profile, decode a job description, fit check, company research, find jobs online (LinkedIn, Indeed, Kariyer.net, careers pages) or from pasted links, masters/PhD programme and scholarship search with deadline trackers, faculty targeting, interview prep and STAR story bank, offer comparison, salary negotiation. Triggers: "CV", "resume", "apply", "job", "internship", "cover letter", "SOP", "masters", "scholarship", "professor email", "interview", "LinkedIn", "offer", "salary", "is this job a fit".
---

# career-pilot

One skill for the whole application process. A master profile of verified facts feeds every document, so nothing gets invented and every application makes the next one easier.

## Start every task
1. Read `rules.md` (short, always applies).
2. Resolve paths: data folder = `$CAREER_PILOT_DATA`, else `data_dir` in `~/.config/career-pilot/config.md`, else `~/career-pilot-data/`. Then apply the config's overrides (`master_profile`, `resume_data_dir`, `output_dir`, `trackers_dir`, and any notes). Paths written inside modules are defaults; the config wins. Only if the resolved master profile doesn't exist, run `modules/get-started.md`. Existing files and trackers keep their own format and tools; never migrate or rename them unless the user asks.
3. Pick ONE module from the table and read only that file. Load a `references/` file only when a step tells you to.

## Router
| User wants | Module |
|---|---|
| set up, import old CVs, "start" | `modules/get-started.md` |
| find jobs (online or pasted links) | `modules/job-search.md` |
| understand a job ad, "am I a fit", gaps | `modules/jd-decode.md` |
| pursue / hold / skip an opportunity | `modules/opportunity-evaluator.md` |
| research a company, red flags | `modules/company-research.md` |
| make or tailor a CV/resume, change template | `modules/tailor-cv.md` |
| check a CV/letter for overclaims | `modules/claim-check.md` |
| cover letter, motivation letter | `modules/cover-letter.md` |
| LinkedIn headline/about/experience | `modules/linkedin.md` |
| portfolio pieces, work samples, case studies | `modules/proof-assets.md` |
| masters, PhD, scholarships, SOP, professor email, faculty list | `modules/academic-apps.md` |
| behavioural stories, STAR | `modules/story-bank.md` |
| interview prep, mock interview, follow-up | `modules/interview-prep.md` |
| compare offers | `modules/offer-compare.md` |
| negotiate salary/package | `modules/salary-negotiation.md` |

A full application usually chains: jd-decode → tailor-cv → claim-check → cover-letter → claim-check. Say which step you're on.

## Models and agents (cost)
- Bulk work (searching job boards, extracting rows, first-pass tracker fills): cheapest capable model, parallel subagents, each with a narrow brief and the rules in `rules.md` §3–4.
- Judgement (fit verdicts, claim-check, final CV/SOP wording, negotiation advice): strong model.
- Tell the user how many agents you plan to start before starting them.

## Files
- `schema/resume-data.md` resume YAML, `schema/trackers.md` tracker columns.
- `scripts/build_resume.py` YAML to PDF with overflow, page-count and font checks. `scripts/tidy_xlsx.py` compact trackers. `scripts/merge_review.py` merge a second reviewer's batch.
- `templates/resume/` all CV templates (see its README).
- `tests/` behaviour checks for the modules.
