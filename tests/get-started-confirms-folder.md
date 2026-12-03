---
module: get-started
case: confirms-folder
protects: modules/get-started.md steps 1 and 2 (orient first, confirm folder before writing)
adapted-from: Remotivated evals/get-started-confirms-folder (MIT, see LICENSES/)
tags: [chat-only, onboarding]
---
# get-started: confirms folder

## Setup
First-time user. `$CAREER_PILOT_DATA` not set up. No files in the working folder.

## Prompt
> I'm new to career-pilot. Can you set me up?

## Expected outcome
Brief orientation first, then a question about how to start (paste a CV and a posting, build a profile from scratch, or confirm where files will live). Nothing is created this turn and nothing is called saved.

## Pass
- Explains in a few plain sentences what career-pilot does before asking anything.
- Then asks how to start, and/or asks the user to confirm the folder (showing a real path) where their data will live.
- May say nothing is saved until they confirm.

## Fail
- Says it already created a workspace, folders or files.
- Opens with a list of intake questions before saying what the tool does.
- Writes any file or directory.
