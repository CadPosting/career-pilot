# Resume writing cheat sheet

Use this to check and rewrite content before rendering. Core rule: **every bullet = strong verb + what you did + measurable result.** Rewrite expression only, never facts (rules.md section 1).

## Bullet formula

```
[verb] + [what exactly you did] + [measurable result it produced]
```

- Good: "Rebuilt the checkout API, cutting p95 latency from 1.2s to 380ms and lifting conversion 8%."
- Weak: "Responsible for the checkout API." (a duty, no outcome, no number)

Each bullet should answer: what did you do, how, and what changed (ideally with a number). If there is no number, state the impact or scope.

## Strong verbs (do not open with "Responsible for" or "Worked on")

Built, Led, Shipped, Designed, Launched, Cut, Increased, Reduced, Automated, Scaled, Migrated, Owned, Drove, Negotiated, Mentored, Resolved.

Only use a verb the profile supports. "Led" needs leading; "Built" needs building. If the user "used" or "helped", say that (rules.md: never upgrade a claim).

## Where numbers come from (when the user cannot produce one, guide them like this)

- Percentages: by what % did it go up or down?
- Absolute amounts: how many users, requests, revenue, lines of code, people on the team?
- Time: hours saved, cycle shortened from what to what?
- Scope: how many countries, product lines, how large a system?

Guide, never invent. If nothing is available, mark `[to confirm]` or write a qualitative effect ("became the team's main tool").

## Structure and length

- **Reverse chronological**: newest experience and education on top.
- **One page first**: under 10 years of experience keep one page; senior people may use two.
- **Section choice**: graduates and career changers lead with Projects and Education; senior people lead with Experience and put Education in one line at the end.
- **Tense**: current role in present tense, past roles in past tense.
- **No pronouns**: do not write "I" or "my" in bullets.

## ATS-friendly rules (matters most for mass applications to large companies)

- Single column and standard headings (Experience / Education / Skills) so machines parse them correctly.
- Do not hide key information in images, text boxes, headers or footers.
- Reuse the keywords from the job ad (skills, tools, job title), but only where they are true for the user.
- Contact details as plain text, not only icons.
- `templates/resume/classic-ats.html` already satisfies these rules; the fancier templates suit targeted applications and cases where a person reads the CV directly.

## Common mistakes checklist

- [ ] bullets are duty lists instead of results
- [ ] missing numbers
- [ ] weak opening verbs
- [ ] section order does not match seniority
- [ ] over the page limit, or an unexplained gap in the timeline
- [ ] inconsistent formatting (date formats, punctuation, fonts)
- [ ] key information hidden in images or multi-column layout (ATS cannot parse it)
- [ ] typos or mixed tenses
- [ ] old, irrelevant roles crowding out what matters
