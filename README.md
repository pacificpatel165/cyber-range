# Cyber-Range

A hands-on **offensive-security practice range** — keyboard reps, not videos. You learn each attack by *running it* against a target you own or a platform that grants permission, then you fix it and detect it. The companion repo to **cyber-forge** (which is the defence/architecture path); this one builds attacker fluency fast.

**Owner:** Prashant · **Started:** October 2026 · **Source course:** TuteDude "Ethical Hacking from Scratch" (used as a map, improved on where there were gaps)

## Why this repo exists
Reading and watching teach you *about* security. Typing teaches you security. Every session here is **30–45 minutes of keyboard work** ending in a visible win — a shell, a captured flag, an exploit that fires, or a diff that proves your fix. No session is "watch me"; every session is "you run it."

## How it's organised
Work moves in **phases**, and each phase is a handful of **sessions**. A *session* is a unit of work, **not a calendar day** — you may finish one in a sitting or spread it over several. You resume where you left off; travel never breaks a streak.

```
Cyber-Range/
  phase-0-range-setup/
    session-01-scope-and-rules/
    session-02-toolbelt-check/
    session-03-stand-up-targets/
    session-04-methodology-map/
  phase-1-recon-and-enum/      (next)
  ...
  templates/        the keyboard-first file templates every session uses
  labs/             reusable docker-compose + helper scripts (the targets live here)
  docs/             how-to-use + the full phase map
  PROGRESS.md       where you track what's done (resume from here)
```

## Each session's files (keyboard-first)
| File | What it's for | Your time |
| --- | --- | --- |
| `01-brief.md` | 1 page max — *why* the attack works + a networking analogy. 5-min read. | read |
| `02-run.md` | **The mission.** Numbered copy-paste commands, expected output after each, a ✅ checkpoint every few steps. | ~70% |
| `03-hunt.md` | *Your turn* — same attack, less hand-holding, a variation you solve. | ~20% |
| `04-questions.md` | Basic / Mid / Advanced, answers hidden under each level (`<details>`). | optional |
| `05-deep-dive.md` | The mechanism underneath + the AI/ML angle. Optional, revisit later. | optional |
| `notes.md` | **Yours** — running command/gotcha log. Claude leaves your "My capture" headings untouched. | yours |

## The learning loop (every attack)
**See it → run it → own it → fix it → detect it.** You learn the attack so you can design the defence — that half (the fix + the detection) is what makes this more than a hacking course.

## Rules of engagement — non-negotiable
You attack **only** systems you own or platforms that grant written permission: your own WSL2 + Docker lab, the deliberately-vulnerable apps you deploy from `labs/`, and PortSwigger Web Security Academy / TryHackMe / Hack The Box / VulnHub. **Never** scan or attack your employer's network, your Internet Service Provider (ISP), or any public Internet Protocol (IP) address you don't own. Isolate lab targets on a Docker network with no route out; snapshot before each session. The full rules live in `phase-0-range-setup/session-01-scope-and-rules/`.

## Environment
Ubuntu (WSL2) + Docker as the base; Kali for tooling. You already run this for cyber-forge — `Cyber-Range` reuses it. See `docs/how-to-use.md`.
