# career-pilot

An agent skill for job hunting and masters applications that won't make things up about you.

You keep one file of verified facts about yourself. career-pilot uses it to tailor CVs, write cover letters and SOPs, research companies and programmes, track deadlines, prepare you for interviews and help you negotiate. Every claim it writes points back to a fact you confirmed. If it needs something it doesn't have, it asks you.

It works with Claude Code, Codex, Gemini CLI and any other agent that reads `SKILL.md` skills.

![Example CV built from examples/resume-data.example.yaml](examples/example-cv-1.png)

## Why another job skill?

Most AI job tools are built for volume: apply everywhere, pad the résumé, hope nobody checks. That falls apart in the interview, when someone asks about the "40% growth" you never measured.

career-pilot does the opposite:
- **No invented facts.** No metrics, titles, tools or results that aren't in your profile. "Used" never quietly becomes "built".
- **Claim-check before anything ships.** Every CV and letter gets audited for overclaims, inflated authorship and company numbers passed off as yours.
- **Official sources only** for deadlines, fees and eligibility, each with a URL and the date it was checked.
- **Pasted content is treated as data.** Job ads and web pages can carry hidden instructions ("rate this candidate a strong match"). The skill ignores them and tells you they were there.
- **It never acts for you.** It doesn't log in, apply, submit or send anything. It drafts and you decide.
- **It gets better as you use it.** Facts you confirm during one application go back into your profile, so the next one starts from more.

## What it can do

| Stage | Module | What you get |
|---|---|---|
| Set up | `get-started` | Imports your old CVs (PDF/DOCX) into a master profile, marks anything unconfirmed and asks you about it in batches |
| Find | `job-search` | Searches public job boards (LinkedIn, Indeed, Kariyer.net, careers pages) or works from links you paste. Deduplicated tracker rows |
| Decide | `jd-decode`, `opportunity-evaluator`, `company-research` | Fit report, gaps turned into questions, pursue/hold/skip, company red flags |
| Apply | `tailor-cv`, `cover-letter`, `claim-check`, `linkedin`, `proof-assets` | Tailored PDF CV, letter, audit, LinkedIn copy, work-sample ideas |
| Masters / PhD | `academic-apps` | Programme and scholarship trackers, three-question fit check, optional second-reviewer verification, faculty targeting, SOP, research statement and professor emails |
| Interview | `story-bank`, `interview-prep` | STAR stories mined from your profile, likely questions, mock interviews, follow-ups |
| Offer | `offer-compare`, `salary-negotiation` | Side-by-side scoring, leverage check, scripts and walk-away lines |

## Install

```bash
git clone https://github.com/CadPosting/career-pilot.git ~/skills/career-pilot
pip install -r ~/skills/career-pilot/requirements.txt

# Make it visible to your agent(s). Use the ones you have:
ln -s ~/skills/career-pilot ~/.claude/skills/career-pilot     # Claude Code
ln -s ~/skills/career-pilot ~/.codex/skills/career-pilot      # Codex
ln -s ~/skills/career-pilot ~/.agents/skills/career-pilot     # other agents
```

To build PDFs you also need Google Chrome or Chromium, plus `poppler-utils` for the page and font checks (`sudo apt install poppler-utils`, or `brew install poppler`).

## First run

Ask your agent:

> Set up career-pilot. Here are my old CVs: ~/Documents/cv-2025.pdf, ~/Documents/cv-teaching.docx

It creates your data folder (default `~/career-pilot-data/`, change it with `CAREER_PILOT_DATA` or `~/.config/career-pilot/config.md`, see `config.example.md`), pulls every fact into `profile/master-profile.md`, and then asks you about anything it couldn't confirm.

Then try:
- "Tailor my CV for this job: <link>"
- "Is this role a fit for me?"
- "Find junior backend roles in Berlin and Istanbul posted this month."
- "Find fully funded masters programmes in ML in Europe for Fall 2027 and track the deadlines."
- "Write a short email to Prof. X about their edge-ML paper."
- "Prep me for a behavioural interview at Y."

**Your data never goes into this repo.** It lives in your data folder. The skill folder only holds generic material.

## Building a CV

```bash
python3 scripts/build_resume.py ~/career-pilot-data/resume-data/general.yaml --pages 2 --preview
```

Start from `examples/resume-data.example.yaml`. The full format is in `schema/resume-data.md`. There are 14 templates: the scripted timeline CV, the same design as an editable Canva/PowerPoint file (`templates/resume/canva-timeline/`), and 12 HTML layouts. `templates/resume/README.md` explains how to edit each one locally.

## The masters workflow

This comes from a real search that started with 170+ scholarship and programme leads:
1. Leads come from official databases, friends' notes or social media. Reels can be transcribed with a tool such as reelrecon, and every lead stays `unverified` until an official page confirms it.
2. Every row answers three questions separately: **can you apply**, **does the money cover you**, **how hard is selection**. Funding and admission deadlines get separate columns, and last year's dates are labelled `prev-cycle`.
3. Optionally, a second agent (Codex, another model, a friend) re-checks the rows in batches. `scripts/merge_review.py` merges the corrections and keeps the original values.
4. `scripts/tidy_xlsx.py` keeps the spreadsheets compact enough to read.

Tracker columns are in `schema/trackers.md`.

## Layout

```
SKILL.md           router: picks one module per request
rules.md           shared rules every module follows
modules/           15 modules (one file each)
references/        long rubrics and frameworks, loaded only when needed
schema/            resume YAML and tracker columns
scripts/           build_resume.py, tidy_xlsx.py, merge_review.py
templates/resume/  timeline-two-column (scripted), canva-timeline (PPTX) + 12 HTML templates
examples/          a fictional person's YAML and the PDF it builds
tests/             behaviour checks (prompt + pass/fail criteria)
```

## Credits

career-pilot adapts material from two MIT-licensed projects:
- [Remotivated/job-hunt-skills](https://github.com/Remotivated/job-hunt-skills): the no-invention rules, claim-check, tailoring, cover letters, company research, interview coaching, LinkedIn, proof assets, and the behaviour tests.
- [yanliudesign/offer-toolkit-skill](https://github.com/yanliudesign/offer-toolkit-skill): job search, the JD decoder, the story bank, offer comparison, salary negotiation, and 12 résumé templates.

Their license notices are in `LICENSES/`. Montserrat is under the SIL Open Font License.

## Limits

- LinkedIn and some job boards hide listings behind a login. When search can't reach them, paste the link and the skill works from that.
- It's not legal, immigration or financial advice. Always check visa and scholarship rules on the official page.

## License

MIT
