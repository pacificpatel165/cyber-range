# Cyber-Range — Progress

Resume from here. A **week** is a numbered unit of work (one 30–45 minute sitting is typical), not seven calendar days — pick up wherever the status says. Update the status when you finish a week; the next week is just the next row.

_Status values: Not started / In progress / Done. "Win logged?" = did you drop the proof (output/screenshot) in the week's `proof/` or note the win in `notes.md`._

## Phase 0 — Range setup
| Week | Topic | Status | Win logged? | Date |
| --- | --- | --- | --- | --- |
| 01 | Scope & rules of engagement | Done | Yes (roe.md reviewed + agreed) | 2026-10-13 |
| 02 | Build attacker box (Kali) + toolbelt | Done | Yes (toolbelt-baseline.txt) | 2026-10-12 |
| 03 | Stand up the practice targets | Done | Yes (isolation + by-name nmap) | 2026-10-13 |
| 04 | Methodology map (kill-chain / ATT&CK) | Done | Yes (methodology-map.md) | 2026-10-13 |

## Phase 1 — Recon & enumeration
| Week | Topic | Status | Win logged? | Date |
| --- | --- | --- | --- | --- |
| 05 | Nmap scan types & timing (SYN/connect/UDP, on the wire) | Done | Yes (`tshark -V` capture of SYN/SYN-ACK/RST) | 2026-10-15 |
| 06 | Nmap Scripting Engine (NSE) | Done | Yes (NSE recon of cr-dvwa/cr-juice: `-sC`, `vuln`, `http-security-headers`, `curl -I`) | 2026-10-16 |
| 07 | Service enumeration drill | Done | Yes (profiled cr-dvwa + cr-juice; found open CORS + `ppp?` ID gap) | 2026-10-24 |
| 08 | Web content discovery (ffuf/gobuster + SecLists) | Done | Yes (`/ftp` open dir + `/rest` API on juice; `php.ini` on dvwa; ffuf JSON loot) | 2026-10-26 |
| 09 | Passive recon / DNS / subdomains | Not started | — | — |
| 10 | Recon toolkit: automate Weeks 5 to 8, then prove a fix with a diff | Done | Yes (real cr-dvwa: 5 findings, directory listing switched off, 4 findings; the diff shows only that fix) | 2027-01-01 |
| 11 | Mystery box: the Phase 1 exam, five flags and a retest | Not started | — | — |

_Deliverable: `recon-toolkit/`, with your own report in `sample-report/my-cr-dvwa.md`._

## Phase 2 — OSINT & social engineering (the defender's side)
| Week | Topic | Status | Win logged? | Date |
| --- | --- | --- | --- | --- |
| 12 | Your own footprint: what your repos and searches tell strangers, and the fix | In progress (A to C done) | Yes (all repos checked: no keys found; next commits carry the private address) | 2027-01-01 |
| 13 | Hidden data in photos and documents: find it, clean it, check again | Not started | — | — |
| 14 | Mail in your name: SPF, DKIM and DMARC, from weak to strong | Not started | — | — |
| 15 | Phishing triage: six mails, and the one no tool can catch | Not started | — | — |
| 16 | Paper trail: the Phase 2 exam, eight facts and one policy | Not started | — | — |

_Deliverable: `osint-defense/` (built and tested). Still yours to add: `osint-defense/my-policy.md`, from Week 16 Part E. Your own results stay in `osint-defense/private/`, which Git ignores._

## Phase 3 — Web applications & Burp Suite (at PortSwigger)
| Week | Topic | Status | Win logged? | Date |
| --- | --- | --- | --- | --- |
| 17–24 | Learn at PortSwigger Web Security Academy, keep your own notes here (`phase-3-web-and-burp/`) | Placeholder, not started | — | — |

_No lessons in this repo for Phase 3. Start with `phase-3-web-and-burp/README.md`. Deliverable: a short report on your three best labs._

## Phases 4 to 10 — theory here, practice elsewhere
| Weeks | Phase | Status | Deliverable |
| --- | --- | --- | --- |
| 25–29 | [Phase 4: Automation and vulnerability scanning](phase-4-automation-and-scanning/README.md) | Theory ready, not started | `vuln-pipeline/` |
| 30–48 | [Phase 5: Core web vulnerabilities](phase-5-core-web-vulnerabilities/README.md) | Theory ready, not started | `secure-web-lab/` |
| 49–60 | [Phase 6: Network and infrastructure](phase-6-network-and-infrastructure/README.md) | Theory ready, not started | `infra-attack-lab/` |
| 61–64 | [Phase 7: Password security](phase-7-password-security/README.md) | Theory ready, not started | `password-security.md` |
| 65–68 | [Phase 8: Using AI to help you test](phase-8-ai-assisted-testing/README.md) | Theory ready, not started | `ai-in-security/` |
| 69–72 | [Phase 9: Reporting, disclosure and routine](phase-9-reporting-and-disclosure/README.md) | Theory and exercises ready, not started | `reporting-kit/` |
| 73–80 | [Phase 10: Capstone, ready for interviews](phase-10-capstone/README.md) | Theory ready, not started | `pentest-capstone/` |

_Read `concepts.md` in each folder first. The README beside it lists where to practise._

## AI security track (runs beside the phases)
| Week | Topic | Status | Win logged? | Date |
| --- | --- | --- | --- | --- |
| AI 01 | garak: first LLM scan, a fix, and a re-scan (`ai-security/week-01-garak-first-scan/`) | Done | Yes (50 prompts each: no rule 29, rule 1 40, rule 2 37 got through; neither prompt rule helped) | 2026-12-30 |
| AI 02 | Poisoned notes: attack NetMind-AI, prompt fix against code fix (`ai-security/week-02-netmind-poisoned-notes/`) | Done | Yes (false approval repeated: no defence 10 of 10, prompt warning 6, code check 0; fix merged in NetMind-AI, 73 tests and a live Chroma check pass) | 2026-12-30 |
| AI 03 | Your first garak contribution: probes that ignore the prompt cap (`ai-security/week-03-garak-contribution/`) | Not started | — | — |

## The phase map
Full plan: `docs/phase-map.md` (and the "Ethical Hacking — Daily Practical Track" doc in the Cyber-Security project). Ten phases, ~80 weeks, foundations → placement-ready capstone.

## Revisit later
Anything you closed early but want a second pass on.

| From | What to revisit | Why | Natural revisit point |
| --- | --- | --- | --- |
| Week 02 | Add a GUI path for Burp Suite / Wireshark — either **WSLg** (display the container's Burp on Windows) or **simpler** (run Burp/Wireshark natively on the host). | CLI toolbelt is in the Kali box; GUI tools were deferred to keep Phase 0 simple. | Start of Phase 3 (Burp Suite mastery) |

## Sister repo
Defence/architecture path: **cyber-forge** (its own `PROGRESS.md`). Suggested rhythm each sitting: 20–45 min keyboard reps here first, then the rest of the time on cyber-forge.
