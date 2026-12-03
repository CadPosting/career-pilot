# Job search: evidence states and ranking

Loaded by `modules/job-search.md`. Evidence is per field: a verified title does not make salary, work mode, posted date or job status verified.

## Evidence hierarchy (strongest first)
1. Official company job page or a visible full job description
2. Public job-board page (LinkedIn public job page, Indeed, Kariyer.net, Glassdoor)
3. Public search-result snippet
4. Inference from title or company

## Field states
| State | Meaning | Tracker display |
|---|---|---|
| `verified` | Visible directly on a public source | the value |
| `partial` | Only in a truncated summary | the value + "(partial)" |
| `inferred` | Derived from title, company or neighbouring signals | the value + "(inferred)" |
| `unknown` | No reliable evidence | the literal word `unknown` |

Never turn `unknown` into a plausible value. Missing posted date does not mean old. A page you cannot reach does not mean the job is closed.

## Deep fit scoring (only for roles whose requirements are visible)
1. Split the ad into Must Have, Nice to Have, Hidden Signals, Hard Gates (details: `references/jd-decode-patterns.md`).
2. Score each requirement against the master profile (only `[OK]` facts):
   - `1.0` direct evidence with project, scope or result
   - `0.5` adjacent evidence, or a claim without detail
   - `0.0` no evidence
3. `Match = 0.60 x MustHave + 0.20 x NiceToHave + 0.20 x HiddenSignalFit`
4. Show a range of plus or minus 5 to 8 points (for example 72-82%), never one decimal.

Caps: one Must Have at 0 caps the score at 75%; two or more cap it at 55%; a failed Hard Gate means exclude from the main list and note why; full ad not visible means no percentage, write `not deep-reviewed`.

## Directional ranking (no full ad)
Internal only, never shown as a match percentage:
- Title / level fit: 0-30
- Profile capability overlap: 0-30
- Domain / scope proximity: 0-20
- Freshness: 0-10
- User preference: 0-10

Order rows by: evidence completeness, then match strength, then posted date, then closeness to the target direction.

## Reason and gap wording
- Deep-reviewed: "Fit reason" cites two concrete profile facts; "gap" names the strongest missing requirement.
- Not reviewed: prefix the reason with `directional:` and say which title, domain or scope signal makes it worth a look; phrase the gap as something to verify, not a known weakness.
- Unreviewed does not mean unqualified. Say so in the hand-over note.
