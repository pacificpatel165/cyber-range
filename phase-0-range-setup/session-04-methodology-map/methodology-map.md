# Cyber-Range methodology map

How the ten phases map onto [MITRE ATT&CK](https://attack.mitre.org/) (Adversarial Tactics, Techniques and Common Knowledge) tactics. Filled by Prashant in Session 4; technique IDs link to attack.mitre.org.

| Phase | Theme | ATT&CK tactic(s) |
| --- | --- | --- |
| 0 | Range setup | _(none — preparation)_ |
| 1 | Scanning, enumeration, recon | Reconnaissance, Discovery |
| 2 | OSINT & social engineering | Reconnaissance, Resource Development, Initial Access |
| 3 | Web architecture + Burp Suite | Discovery, Initial Access |
| 4 | Automation & fuzzing | Reconnaissance, Discovery |
| 5 | Core web vulnerabilities | Initial Access, Execution, Credential Access, Discovery |
| 6 | Network & infrastructure hacking | Initial Access, Execution, Privilege Escalation, Lateral Movement, Persistence |
| 7 | Password cracking | Credential Access |
| 8 | AI assistance in hacking | Initial Access, Collection, Command and Control, Impact |
| 9 | Reporting & disclosure | _(none — post-engagement)_ |
| 10 | Capstone chain | _(all — a full walk)_ |

## My first walk (Session 4, Part B)
| Action | Command / step | Tactic | Technique |
| --- | --- | --- | --- |
| Read target headers | `curl -sI http://127.0.0.1:8080/` | Reconnaissance | [T1595 Active Scanning](https://attack.mitre.org/techniques/T1595/) |
| List linked pages | `curl -sL http://127.0.0.1:8080/ \| grep -oiE '(href\|action\|src)='` | Discovery | — (web-surface mapping) |
| Service / version scan from the attacker box | `nmap -sV cr-dvwa` → `80/tcp open http Apache httpd 2.4.25 (Debian)` | Discovery | [T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/) |
| Log in with default creds `admin`/`password` on the Brute Force page | browser | Credential Access | [T1078 Valid Accounts](https://attack.mitre.org/techniques/T1078/) — vs [T1110 Brute Force](https://attack.mitre.org/techniques/T1110/) when you try *many* |

## Notes on my mapping
- **Phase 8 (AI assistance in hacking)** — I mapped it to **Initial Access, Collection, Command and Control, Impact**: AI used to gain access (prompt-injection), gather/collate data, drive operations, and cause impact — plus attacking the model itself. (The standard reference treats it as cross-cutting — AI helps triage/recon — with *attacking AI* landing on Initial Access/Impact. Both are defensible; the point is reasoning about where AI touches the chain.)
- **The Cyber Kill Chain's 7 stages** (Recon → Weaponise → Deliver → Exploit → Install → C2 → Actions on Objectives) map roughly onto these tactics in order; ATT&CK just gives far more granularity.
