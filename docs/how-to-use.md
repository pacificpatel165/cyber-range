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

## Delivery workflow — single writer (unchanged from cyber-forge)
To avoid sync collisions, **Claude is the single writer of every tracked repo file** — including fill-in files like `methodology-map.md`, `notes.md`, and baselines. The split:

1. **You** run the labs and experiment, then **send Claude your inputs** (tactic answers, your "first walk," note drafts, results).
2. **Claude** formats them correctly and writes to the Windows staging copy at `C:\MyWorkSpace\AI-Projects\Cyber-Range`.
3. **You** pull it into the WSL repo with `bash sync-from-windows.sh` (one direction, Windows→WSL), review, and `git commit` / `push`.

You never hand-edit a tracked repo file, and Claude never asks you to — that one-writer rule is what keeps the Windows and WSL copies from diverging. (Your personal scratch under a `proof/` folder or a `## My capture` heading is yours alone; Claude leaves those untouched.) You create the GitHub repo and do all check-ins.

## Rules of engagement
See `phase-0-range-setup/session-01-scope-and-rules/`. One line, always true: **only targets you own or are given permission to test.**
