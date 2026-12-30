# How to use Cyber-Range

## The rhythm
- A **week** is a numbered unit of 30–45 minutes of keyboard work, named like cyber-forge's weeks. It is **not** seven calendar days: do it when you sit down, resume where you left off.
- Open the week folder, read `01-brief.md` (5 min), then **work from `02-run.md`** — that's the keyboard mission. Finish with `03-hunt.md` if you have time. `04-questions.md` and `05-deep-dive.md` are optional/revisit.
- Every week ends in a **win** you can see. Drop the proof in the week's `proof/` folder (git-ignored by default) or log it in `notes.md`.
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

## Container namespaces (no mixup in Docker Desktop)
Every lab is its **own Docker Compose project** so containers group cleanly and never collide:

| Lab | Compose project (`name:`) | Container names | Networks |
| --- | --- | --- | --- |
| **Core range** (shared, used every phase) | `cyber-range` | `cr-attacker`, `cr-dvwa`, `cr-juice` | `cr_range_net` |
| Phase-0 proxy deep-dive | `cr-phase0-proxy` | `cr-p0-proxy`, `cr-p0-dvwa`, `cr-p0-juice` | `cr_p0_edge_net`, `cr_p0_internal_net` |
| **Future phase-specific targets** | `cr-phaseNN-<thing>` (e.g. `cr-phase05-crapi`) | `cr-pNN-<thing>` | `cr_pNN_<thing>_net` |

Rules of the convention:
- The **core range is cross-phase** — it is *not* owned by one phase, so it stays the `cyber-range` project (that's why it shows as one group, separate from `cyber-forge`). Phases 1–4 and most of 5 just reuse it; they add **no** new containers.
- A phase that introduces its **own** vulnerable target (e.g. crAPI in Phase 5, Metasploitable in Phase 6) gets its **own** project `cr-phaseNN-*` and `cr-pNN-*` names — so it's a distinct Docker Desktop group and can't orphan or rename-clash with the core range.
- Two labs can share **host ports** (e.g. 8080/3000). Different project ≠ no port clash — bring one **down** before `up`-ing another that publishes the same port.

## Rules of engagement
See `phase-0-range-setup/week-01-scope-and-rules/`. One line, always true: **only targets you own or are given permission to test.**
