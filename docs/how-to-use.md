# How to use Cyber-Range

## The rhythm
- A **session** is 30–45 minutes of keyboard work. It is a *unit*, not a calendar day — do it when you sit down, resume where you left off.
- Open the session folder, read `01-brief.md` (5 min), then **work from `02-run.md`** — that's the keyboard mission. Finish with `03-hunt.md` if you have time. `04-questions.md` and `05-deep-dive.md` are optional/revisit.
- Every session ends in a **win** you can see. Drop the proof in the session's `proof/` folder (git-ignored by default) or log it in `notes.md`.
- Update `PROGRESS.md` and move to the next row.

## Daily split (your plan)
Each sitting: **Cyber-Range first** (20–45 min keyboard reps), then the rest of the time on **cyber-forge** (defence/architecture). Offence fluency here makes the cyber-forge web/detection weeks far easier later.

## The file format
Keyboard-first. `02-run.md` is the centre of gravity: numbered copy-paste commands, an expected result after each, a ✅ checkpoint every few steps — so you always know it worked before moving on.

## Delivery workflow (unchanged from cyber-forge)
Claude writes canonical content to the Windows staging copy at `C:\MyWorkSpace\AI-Projects\Cyber-Range`. You rsync it into the WSL repo with `sync-from-windows.sh`, review, and commit. You are the one who creates the GitHub repo and does the check-ins.

## Rules of engagement
See `phase-0-range-setup/session-01-scope-and-rules/`. One line, always true: **only targets you own or are given permission to test.**
