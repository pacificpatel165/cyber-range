# Week 4 · Methodology map — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why a map matters](#why-a-map-matters)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
Learn the **map every attacker follows** — recon → weaponise → deliver → exploit → install → command-and-control → actions — so every later week has a place to hang itself, and you always know *which phase you're in*.

![Three actions from the first walk, each with its tactic and technique](img/name-the-action.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why a map matters
Random tool use is how beginners stay beginners. Professionals work to a methodology: a known sequence of phases, each with a goal. Two standard maps:
- **The Cyber Kill Chain** (Lockheed Martin) — 7 linear stages of an intrusion. Good for the big-picture story.
- **MITRE ATT&CK** (Adversarial Tactics, Techniques and Common Knowledge, by the MITRE Corporation) — a matrix of **tactics** (the attacker's goal at a step, e.g. *Initial Access*, *Privilege Escalation*) and **techniques** (how they achieve it, each with an ID like [`T1190`](https://attack.mitre.org/techniques/T1190/) Exploit Public-Facing Application). This is the lingua franca of modern blue and red teams. Explore the live matrix: **[attack.mitre.org](https://attack.mitre.org/)**.

You'll use ATT&CK tactics as the spine: every Cyber-Range phase maps to one or more of them.

## Networking analogy
It's a **protocol state machine**. A TCP connection moves SYN → SYN/ACK → ESTABLISHED → … and you always know which state you're in and what transitions are legal. An intrusion has states too; the methodology is the state diagram, and ATT&CK is the field guide to the transitions.

## What you'll do this week
- Map the ten Cyber-Range phases onto ATT&CK tactics (a table you keep).
- Do a tiny, real recon pass on your own DVWA target and label each action with its tactic — so the abstraction becomes concrete immediately.

## Scope guard
Target: your own `DVWA` (from Week 3), localhost only. Recon only — nothing exploited this week.
