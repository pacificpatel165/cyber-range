# Cyber-Range methodology map

How the ten phases map onto MITRE ATT&CK (Adversarial Tactics, Techniques and Common Knowledge) tactics. Fill the tactic column yourself first; a reference is hidden at the bottom.

| Phase | Theme | ATT&CK tactic(s) |
| --- | --- | --- |
| 0 | Range setup | _(none — preparation)_ |
| 1 | Scanning, enumeration, recon | |
| 2 | OSINT & social engineering | |
| 3 | Web architecture + Burp Suite | |
| 4 | Automation & fuzzing | |
| 5 | Core web vulnerabilities | |
| 6 | Network & infrastructure hacking | |
| 7 | Password cracking | |
| 8 | AI assistance in hacking | |
| 9 | Reporting & disclosure | _(none — post-engagement)_ |
| 10 | Capstone chain | _(all — a full walk)_ |

## My first walk (from Session 4, Part B)
| Action | Command | Tactic | Technique ID |
| --- | --- | --- | --- |
| Read target headers | `curl -sI :8080` | Reconnaissance | T1590 / T1595 |
| List linked pages | `curl :8080 \| grep href` | Discovery | — |
| Locate login form | browser, Brute Force page | Credential Access | T1110 |

<details><summary>Show reference mapping</summary>

| Phase | ATT&CK tactic(s) |
| --- | --- |
| 1 | Reconnaissance, Discovery |
| 2 | Reconnaissance, Resource Development, Initial Access (phishing concept) |
| 3 | Discovery (web surface), Initial Access (tooling to find the way in) |
| 4 | Reconnaissance, Discovery (automated) |
| 5 | Initial Access, Execution, Credential Access, Discovery (web exploitation) |
| 6 | Initial Access, Execution, Privilege Escalation, Lateral Movement, Persistence |
| 7 | Credential Access |
| 8 | (cross-cutting — assists triage/recon; and *attacking AI* = Initial Access/Impact on the model) |

Note: the Cyber Kill Chain's 7 stages (Recon → Weaponise → Deliver → Exploit → Install → C2 → Actions on Objectives) map roughly onto these tactics in order; ATT&CK just gives you far more granularity.

</details>
