# Cyber-Range — Phase map

Ten phases, ~80 sessions, derived from the TuteDude course and improved where it had gaps. A **session** is a unit of work (30–45 min keyboard), not a calendar day. Full narrative plan: the "Ethical Hacking — Daily Practical Track" doc in the Cyber-Security project.

| Phase | Course modules | Sessions | Theme | Level |
| --- | --- | --- | --- | --- |
| 0 | 1, 2, 3, 4, 5 | S1–S4 | Range setup: scope, toolbelt, targets, methodology | Easy |
| 1 | 6, 9 | S5–S11 | Scanning, enumeration, recon | Easy→Medium |
| 2 | 8 | S12–S16 | OSINT & social engineering (awareness/defensive) | Easy→Medium |
| 3 | 7, 11 | S17–S24 | Web architecture + Burp Suite mastery | Medium |
| 4 | 10 | S25–S29 | Automation & vulnerability fuzzing | Medium |
| 5 | 13, 14, 15 | S30–S48 | Core web vulnerabilities (the heart) | Medium→Advanced |
| 6 | 12 | S49–S60 | Network & infrastructure hacking | Medium→Advanced |
| 7 | 16 | S61–S64 | Password cracking | Medium |
| 8 | 17 | S65–S68 | AI assistance in hacking | Medium |
| 9 | 18, 19 | S69–S72 | Reporting, disclosure & routine | Easy |
| 10 | 20 + capstone | S73–S80 | Placement-ready capstone chain | Advanced |

Each phase ends in a small deliverable committed to this repo, so the practice doubles as portfolio evidence. Phases are generated one at a time — finish one, ask for the next.

## Practice targets (stood up once in Phase 0, reused everywhere)
| Target | What it is | From |
| --- | --- | --- |
| DVWA (Damn Vulnerable Web Application) | Graded web-vuln sandbox | `labs/docker-compose.range.yml` |
| OWASP Juice Shop | Modern vulnerable single-page shop + scoreboard | `labs/docker-compose.range.yml` |
| crAPI (completely ridiculous API) | Vulnerable REST + GraphQL API | its own compose (Phase 5) |
| Metasploitable 2 | Vulnerable Linux host | VirtualBox VM, host-only (Phase 6) |
| PortSwigger Web Security Academy | Free hosted graded web-vuln labs | portswigger.net/web-security |
| TryHackMe / Hack The Box | Guided rooms / harder machines | free tier |

> OWASP = Open Worldwide Application Security Project. PortSwigger makes Burp Suite; their Academy labs are the best free web-vuln practice.
