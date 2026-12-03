# JD decode patterns

Loaded by `modules/jd-decode.md`. Two uses: translate marketing language into what the hiring manager likely means, and infer the kind of person wanted from repeated wording. Everything here is a reading, not a fact. Label it "inferred from <phrase in the ad>".

## 1. Phrase translation
| Ad says | Likely meaning |
|---|---|
| "strong experience with X" | Done X once or twice and can explain it; not necessarily years of expertise |
| "deep expertise in X" | Real 5+ years of X that a reference check could confirm |
| "passion for X" | No hard experience bar, but you must show genuine interest |
| "working knowledge of X" | Heard of it and can talk about it |
| "exposure to X" | Optional nice to have |
| "you've shipped ..." with named artifacts | A portfolio or case study is expected |
| "thrive in fast-paced environment" | Pace is high, direction changes, possible overtime |
| "comfortable with ambiguity" | No requirements doc; you define the problem |
| "wear many hats" | Short on people, fuzzy boundaries, early stage |
| "self-starter" | Little management; you push things yourself |
| "collaborate cross-functionally" | Coordination cost and politics, lots of communication |
| "data-driven" | Decisions need numbers behind them |
| "high bar / craft / pixel-perfect" | Strict review, several iterations, portfolio gets scrutinised |
| "0 to 1" | No existing framework, exploration stage |
| "1 to N" / "scaling" | Product-market fit exists, growth and maturing work |
| "transform / modernize" | Legacy system, rebuild period |
| "player-coach" | Individual work plus managing people, roughly 1.5x load |

## 2. Hidden signals
| Repeated wording | Reading |
|---|---|
| ambiguity, no playbook, undefined | Wants a self-directed person who defines the problem |
| ownership, accountable, end-to-end | Expects full responsibility, not a single piece |
| structured, process, established | Executor profile; there is a process to follow |
| influence, align, partner, persuade | High politics density, much cross-team persuasion |
| autonomous, independent work | Mostly individual contribution, fewer meetings |
| fast-paced, ship fast, scrappy | Fast pace or early stage |
| thoughtful, deliberate, measured | Slower pace, decision quality matters |
| mission-driven, impact | Culture-fit questions likely; pay may sit lower |
| ego-less, humble | Past collaboration problems; soft skills are probed |
| bold, opinionated, strong POV | You must push views; passive people get filtered out |
| first X hire, build the team | Early, you set up everything |
| mature, established, optimize | Maintenance and optimisation |

Level hints: "manage N people" means manager or lead and above; "set vision / strategy" means principal or director; "execute against roadmap" means IC, mid to senior; "thought partner to CEO" means principal or lead; "first X hire" looks like IC but carries lead-level work.

## 3. Red flags
| Ad says | Watch for |
|---|---|
| "wear many hats" plus five duties | One person doing three jobs |
| "fast-paced" plus "no work-life trade-off" | Heavy overtime |
| "we're like a family" | Blurred boundaries |
| "rockstar / ninja / 10x" | Unprofessional or immature culture |
| very wide salary range | Unclear level, lowball risk |
| 10+ must-haves | Hiring manager unsure what they want; random screening |
| posted for 6+ months | Internal disagreement on scope, level or pay |
| wildly different skills in one role | Trying to hire one person for several jobs |

## 4. Match rubric (used for the fit-report requirements matrix)
Per requirement, scored against `[OK]` profile facts only:
- Full hit = 1.0: direct evidence (specific project or role), quantified or verifiable detail, recent (mostly within 3 years).
- Partial = 0.5: adjacent domain, claim without detail, older (3-7 years), or the user contributed where the ad says "led".
- Miss = 0.0: nothing in the profile, even if the user says they can. If it is not in the profile it cannot be claimed; ask the user, and if confirmed add it to the profile first.

`MustHaveScore` = average of Must Have scores; `NiceToHaveScore` likewise; `HiddenSignalFit` = average over the 3-5 strongest signals scored 1 (clearly fits), 0.5 (neutral or unclear), 0 (counter-signal).
`Match = 0.6 x MustHave + 0.2 x NiceToHave + 0.2 x HiddenSignalFit`. Caps as in `references/job-search-evidence-ranking.md`; a gate-type must-have (required licence, work authorisation) that fails drops the result to 25-35%.

| Range | Band | Meaning |
|---|---|---|
| 85%+ | Direct fit | Little tailoring needed |
| 70-85% | Strong | Tailoring and a referral help a lot |
| 55-70% | Medium | One or two clear gaps to close |
| 40-55% | Weak | Depends on the user's opportunity cost |
| under 40% | No fit | Do not apply unless there is a special route |

Always give a range (plus or minus 5-8 points), never a point score.

## 5. Gaps and risks
Gap tiers:
- **Fixable (within 30 days)**: adjacent experience not highlighted or worded well; a short-to-learn tool or cert; a portfolio case that can be split from an existing project. Say how: "split part Y out of project X into a case, add these three facts".
- **Hard (cannot be fixed soon)**: years of industry experience, leadership that needs time, scale or stage, structural conditions (degree, nationality, visa). Either own it and tell a story from adjacent experience, or skip the role.
- **Not important**: nice to have, boilerplate (every ad lists "communication skills"), or a duplicate. Leave out of the final gap list.

Risk is different from gap. Gap = what the profile lacks. Risk = what the hiring manager will worry about: background jump (industry, company size, role), stability (short stints, gaps), level jump, direction mismatch, pay expectation, visa / location / time zone. For each risk give how the manager may question it and how the user can answer, ideally pointing to a story in `profile/story-bank/`.

## 6. Go / no-go (optional, only if the user asks "should I apply")
Score five dimensions 0 to 1 and weight them:
`0.30 Match + 0.25 Trajectory fit + 0.20 (1 - Risk) + 0.15 Compensation/terms + 0.10 Opportunity cost`

Match: 85%+ is 1.0, 70-85 is 0.8, 55-70 is 0.5, 40-55 is 0.3, under 40 is 0.
Result bands: 0.85+ strongly apply (rare, no real downside); 0.70-0.85 apply, maybe tailor or get a referral; 0.55-0.70 optional; 0.40-0.55 not a priority; under 0.40 do not apply.

Deal-breakers cap the verdict at 2 stars equivalent: visa mismatch with no sponsorship, location unacceptable and no remote, a missing hard gate, pay clearly below the user's floor, under 30% match, a rejection by the same employer for the same role in the last 12 months.

Ask about the user's pipeline first: the same ad deserves a different answer with three offers in hand than with none. Be honest when the answer is "no". Every score needs a stated basis from the ad or the matrix. Never promise an interview probability; if you give one, give a wide range and say it is a rough estimate.
