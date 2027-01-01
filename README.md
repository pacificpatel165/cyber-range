# Cyber-Range

[![check](https://github.com/pacificpatel165/cyber-range/actions/workflows/check.yml/badge.svg)](https://github.com/pacificpatel165/cyber-range/actions/workflows/check.yml)

A hands-on **offensive-security practice range** — keyboard reps, not videos. You learn each attack by *running it* against a target you own or a platform that grants permission, then you fix it and detect it. The companion repo to **cyber-forge** (which is the defence/architecture path); this one builds attacker fluency fast.

**Owner:** Prashant · **Started:** October 2026 · **Source course:** TuteDude "Ethical Hacking from Scratch" (used as a map, improved on where there were gaps)

## Why this repo exists
Reading and watching teach you *about* security. Typing teaches you security. Every week here is **30–45 minutes of keyboard work** ending in a visible win — a shell, a captured flag, an exploit that fires, or a diff that proves your fix. No week is "watch me"; every week is "you run it."

## How it's organised
Work moves in **phases**, and each phase is a handful of **weeks**. A *week* is a numbered unit of work (same naming as cyber-forge), **not seven calendar days** — most take one 30–45 minute sitting, and you can spread one over several. You resume where you left off; travel never breaks a streak.

```
Cyber-Range/
  phase-0-range-setup/
    week-01-scope-and-rules/
    week-02-toolbelt-check/
    week-03-stand-up-targets/
    week-04-methodology-map/
  phase-1-recon-and-enum/
    week-05-nmap-scan-types/
    week-06-nmap-scripting-engine/
    week-07-service-enumeration/
    week-08-content-discovery/
    week-09-passive-recon/
    week-10-recon-toolkit/
    week-11-mystery-box/
  phase-2-osint-and-social-engineering/
    week-12-own-footprint/
    week-13-hidden-data/
    week-14-mail-domain-defence/
    week-15-phishing-triage/
    week-16-paper-trail/
  phase-3-web-and-burp/   placeholder: learn at PortSwigger, keep your notes here
  phase-4-automation-and-scanning/
  phase-5-core-web-vulnerabilities/
  phase-6-network-and-infrastructure/
  phase-7-password-security/
  phase-8-ai-assisted-testing/
  phase-9-reporting-and-disclosure/
  phase-10-capstone/   Phases 4 to 10: the theory, and where to practise
  templates/        the keyboard-first file templates every week uses
  ai-security/      attacking and testing AI systems (own week numbers, starts with garak)
  recon-toolkit/    Phase 1 deliverable: scan, report and compare your lab targets
  osint-defense/    Phase 2 deliverable: check what you give away, and stop it
  reporting-kit/    Phase 9: report and mail templates, and a CVSS 3.1 calculator
  tools/            check_repo.py: broken links, anchors, scripts. run-tests.sh: all tests
  labs/             reusable docker-compose + helper scripts (the targets live here)
  docs/             how-to-use, the full phase map, the certification map
  PROGRESS.md       where you track what's done (resume from here)
```

## Each week's files (keyboard-first)
| File | What it's for | Your time |
| --- | --- | --- |
| `01-brief.md` | 1 page max — *why* the attack works + a networking analogy. 5-min read. | read |
| `02-run.md` | **The mission.** Numbered copy-paste commands, expected output after each, a ✅ checkpoint every few steps. | ~70% |
| `03-hunt.md` | *Your turn* — same attack, less hand-holding, a variation you solve. | ~20% |
| `visual-lesson.html` | Interactive recap: step through one story, quick patterns, words. Open in a browser (every week). | ~10 min |
| `04-questions.md` | Basic / Mid / Advanced, answers hidden under each level (`<details>`). | optional |
| `05-deep-dive.md` | The mechanism underneath + the AI/ML angle. Optional, revisit later. | optional |
| `notes.md` | **Yours** — running command/gotcha log. Claude leaves your "My capture" headings untouched. | yours |

## The learning loop (every attack)
**See it → run it → own it → fix it → detect it.** You learn the attack so you can design the defence — that half (the fix + the detection) is what makes this more than a hacking course.

## Rules of engagement — non-negotiable
You attack **only** systems you own or platforms that grant written permission: your own WSL2 + Docker lab, the deliberately-vulnerable apps you deploy from `labs/`, and PortSwigger Web Security Academy / TryHackMe / Hack The Box / VulnHub. **Never** scan or attack your employer's network, your Internet Service Provider (ISP), or any public Internet Protocol (IP) address you don't own. Keep lab target ports bound to `127.0.0.1`, so nobody else can reach them; snapshot before each sitting. The full rules live in `phase-0-range-setup/week-01-scope-and-rules/`.

## Environment
Ubuntu (WSL2) + Docker as the base; Kali for tooling. You already run this for cyber-forge — `Cyber-Range` reuses it. See `docs/how-to-use.md`.
