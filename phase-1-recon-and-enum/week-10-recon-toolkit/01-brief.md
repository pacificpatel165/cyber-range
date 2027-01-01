# Week 10 · Recon toolkit: Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why automate it](#why-automate-it)
- [The terrain: five steps, five kinds of answer](#the-terrain-five-steps-five-kinds-of-answer)
- [Three rules that make a scanner honest](#three-rules-that-make-a-scanner-honest)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
Everything you typed by hand in Weeks 5 to 8 becomes **one command**, and a second command tells you **what changed**.

![The recon pipeline, from the scope check to the diff](img/recon-pipeline.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why automate it
One scan by hand is learning. The tenth is a chance to forget a step. A script runs the same steps in the same order, so two runs can be **compared**. That comparison is the real prize: "a new port opened on Tuesday" is news, and "port 80 is open" is not.

Real teams call this attack surface monitoring. Attackers do it to you, so defenders do it to themselves first.

## The terrain: five steps, five kinds of answer

| Step | Tool | Talks to | Gives you | You learned it in |
| --- | --- | --- | --- | --- |
| 1. Ports | `nmap -p-` | TCP (Transmission Control Protocol) | which doors are open | Week 5 |
| 2. Services | `nmap -sV` | the program behind the port | name and version | Week 7 |
| 3. Web profile | Python | HTTP (HyperText Transfer Protocol) | headers, cookies, methods | Weeks 6 and 7 |
| 4. Content | `ffuf` | the web app's paths | hidden folders and files | Week 8 |
| 5. Report and diff | Python | nothing, only saved files | findings, evidence, fixes, changes | this week |

Each step feeds the next. A wrong answer in step 1 makes every later step wrong, so mistakes must be visible.

**Where is Week 9?** Passive recon comes first in a real job. Your range has no public records, so there is nothing to read. That step is left out here on purpose.

## Three rules that make a scanner honest

| Rule | Why | What the toolkit does |
| --- | --- | --- |
| **Failed is not empty** | "ffuf crashed" and "nothing found" look the same in a careless report | Failed steps go to the top of the report. The diff says *unknown*, never *gone* |
| **Do not trust one tool** | nmap calls Juice Shop `ppp?` | It asks every open port "do you speak HTTP?" |
| **Do not trust the target** | Page titles and headers are written by the other side | It cleans that text before it reaches your report, and never saves cookie values |

The third rule is AI Week 2 again: text from outside is data, not instructions.

## Networking analogy
It is the step from typing `show` commands on one router to a **network management system**: poll every device the same way, store the answers in a structure, and alert on the difference between two polls. You built that with NETCONF and YANG. Here JSON (JavaScript Object Notation) is the data model and the diff is the alarm.

## What you'll do this week
- Try to misuse the tool, and watch the scope guard refuse.
- Scan both targets and check the report against your own Week 7 and 8 notes.
- Fix one finding on DVWA (Damn Vulnerable Web Application) and **prove the fix with the diff**.
- Catch your own scan in the target's log.
- Write a finding rule of your own.

ATT&CK techniques: [T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/) and [T1595.003 Wordlist Scanning](https://attack.mitre.org/techniques/T1595/003/).

## Scope guard
This week: `cr-dvwa` and `cr-juice` only. An automated scanner makes a wrong target easy, so the limit is in the code. A target must be **named in `scope.txt`** and must **resolve to a private address**. One bad name stops the whole command. Never remove this check to "just try something".
