# Cyber-Range — Phase map

Ten phases, ~80 weeks, derived from the TuteDude course and improved where it had gaps. A **week** is a numbered unit of work (30–45 min keyboard), named to match cyber-forge. It is not seven calendar days. Full narrative plan: the "Ethical Hacking — Daily Practical Track" doc in the Cyber-Security project.

| Phase | Course modules | Weeks | Theme | Level |
| --- | --- | --- | --- | --- |
| 0 | 1, 2, 3, 4, 5 | W1–W4 | Range setup: scope, toolbelt, targets, methodology | Easy |
| 1 | 6, 9 | W5–W11 | Scanning, enumeration, recon | Easy→Medium |
| 2 | 8 | W12–W16 | OSINT & social engineering (awareness/defensive) | Easy→Medium |
| 3 | 7, 11 | W17–W24 | Web architecture + Burp Suite mastery. [Placeholder: learn it at PortSwigger](../phase-3-web-and-burp/README.md) | Medium |
| 4 | 10 | W25–W29 | Automation & vulnerability fuzzing. [Theory](../phase-4-automation-and-scanning/README.md) | Medium |
| 5 | 13, 14, 15 | W30–W48 | Core web vulnerabilities (the heart). [Theory](../phase-5-core-web-vulnerabilities/README.md) | Medium→Advanced |
| 6 | 12 | W49–W60 | Network & infrastructure hacking. [Theory](../phase-6-network-and-infrastructure/README.md) | Medium→Advanced |
| 7 | 16 | W61–W64 | Password cracking. [Theory](../phase-7-password-security/README.md) | Medium |
| 8 | 17 | W65–W68 | AI-assisted offence (using AI to help you test). [Theory](../phase-8-ai-assisted-testing/README.md) | Medium |
| 9 | 18, 19 | W69–W72 | Reporting, disclosure & routine. [Theory and exercises](../phase-9-reporting-and-disclosure/README.md) | Easy |
| 10 | 20 + capstone | W73–W80 | Placement-ready capstone chain. [Theory](../phase-10-capstone/README.md) | Advanced |

**Parallel track:** [`ai-security/`](../ai-security/README.md) is about *attacking AI systems* (garak, prompt injection, OWASP Top 10 for LLM Applications). It is separate from Phase 8 and has its own week numbers, starting with [Week 01, garak](../ai-security/week-01-garak-first-scan/01-brief.md).

Each phase ends in a small deliverable committed to this repo, so the practice doubles as portfolio evidence. Phases 0 to 2 have full lessons. Phases 4 to 10 have the theory and places to practise, and Phase 9 also has exercises. Phase 3 is a guide to PortSwigger.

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
