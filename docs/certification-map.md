# Certification map

Which weeks prepare you for which exam topics, and where the gaps are. Exam facts checked on **1 January 2027**. Exams change, so look at the official page before you book.

**Words used here**

| Word | Meaning |
| --- | --- |
| **Hands-on** | A week in this repo makes you do it yourself. It counts for you only when that week says Done in [PROGRESS.md](../PROGRESS.md) |
| **Partly** | The repo touches it. You still need to study it |
| **Gap** | Not in this repo yet |

Only weeks that are **built** count: Weeks 1 to 16 and AI Weeks 1 to 3. Later phases are not counted.

---

## Contents

- [Which exam first?](#which-exam-first)
- [Security+ (SY0-801)](#security-sy0-801)
- [PenTest+ (PT0-003)](#pentest-pt0-003)
- [CEH (312-50, version 13)](#ceh-312-50-version-13)
- [What the map shows](#what-the-map-shows)
- [Official pages](#official-pages)

---

## Which exam first?

| Exam | Level | State on 1 January 2027 | Fit with your repos |
| --- | --- | --- | --- |
| **Security+** SY0-801 | entry, broad | New since 17 November 2026 | Best first exam. cyber-forge covers most of it, and this repo adds the practice |
| Security+ SY0-701 | entry, broad | English exam ends 11 June 2027 | Only if you already study with 701 material |
| **PenTest+** PT0-003 | middle, offensive | Since December 2024. CompTIA estimates the end in 2027 | Good second exam. Attacks and post-exploitation are still a gap |
| CEH 312-50 | middle, offensive | Blueprint 5, nine domains | Well known to employers, and expensive. Needs official training or two years of proven security work |

Both Security+ versions give the same certificate. For a new start, choose **SY0-801**: it is the newer one, and it has a topic on AI (Artificial Intelligence) threats, and AI Weeks 1 and 2 are already done.

## Security+ (SY0-801)

| Domain | Weight | In this repo | State |
| --- | --- | --- | --- |
| 1. General Security Concepts | 16% | Controls and change: Week 10 (fix, then prove it). Cryptography: not here | Partly |
| 2. Threats, Vulnerabilities, and Attacks | 24% | Attack surface: Weeks 5 to 11. People and mail: Weeks 12 to 16. **AI threats (2.6): AI Weeks 1 and 2** | Hands-on |
| 3. Security Architecture | 19% | Lab network and closed ports: Week 3. The rest is in cyber-forge | Partly |
| 4. Security Operations | 27% | Vulnerability handling (4.3): Weeks 10 and 11. Logs: `who_scanned.py`. Automation (4.6): Week 10. Identity and incident response: not here | Partly |
| 5. Security Program Management and Oversight | 14% | Rules: Week 1. Awareness and policy (5.6): Weeks 15 and 16. Risk, third parties, audits: not here | Partly |

**Study in cyber-forge:** cryptography and certificates (Weeks 4 to 6), identity and access (Weeks 7 and 8), logs (Week 9), firewalls and VPN (Weeks 16 and 17), vulnerability management (Week 23), exam review (Week 24). Its weeks from 16 on are still short outlines, so use the official list beside them. **Check from the official list:** backup and recovery, incident response, risk, third parties, audits.

## PenTest+ (PT0-003)

| Domain | Weight | In this repo | State |
| --- | --- | --- | --- |
| 1. Engagement Management | 13% | Scope and rules: Week 1. ATT&CK: Week 4. Report: Week 10. Findings and retest: Week 11 | Hands-on |
| 2. Reconnaissance and Enumeration | 21% | Weeks 5 to 11, and your own toolkit (2.3, change scripts) | Hands-on |
| 3. Vulnerability Discovery and Analysis | 17% | Reading results: Weeks 7, 10 and 11. Scanners such as nikto and nuclei: not yet | Partly |
| 4. Attacks and Exploits | 35% | AI attacks on your own model: AI Weeks 1 and 2. Web, network, login, cloud and wireless attacks: not here | **Gap** |
| 5. Post-exploitation and Lateral Movement | 14% | Not here | **Gap** |

**Be honest with yourself:** almost half of this exam (domains 4 and 5, 49%) is not practised in this repo yet. cyber-forge Weeks 18 to 22 explain web weaknesses from the defence side, which helps, but it is not attack practice. Use the practice sites on your approved list, such as PortSwigger Web Security Academy and TryHackMe.

## CEH (312-50, version 13)

CEH means Certified Ethical Hacker.

| Domain | Weight | In this repo | State |
| --- | --- | --- | --- |
| 1. Information Security and Ethical Hacking Overview | 6% | Weeks 1 and 4 | Hands-on |
| 2. Reconnaissance Techniques | 17% | Weeks 5 to 12 | Hands-on |
| 3. System Hacking Phases and Attack Techniques | 15% | Analysis only: Weeks 7, 10 and 11 | **Gap**, mostly |
| 4. Network and Perimeter Hacking | 24% | Social engineering: Weeks 15 and 16. Sniffing and firewalls: cyber-forge Weeks 13, 14 and 16 | Partly |
| 5. Web Application Hacking | 14% | Web server profile only: Weeks 7, 8 and 10 | **Gap**, mostly |
| 6. Wireless Network Hacking | 5% | Not here | **Gap** |
| 7. Mobile Platform, IoT, and OT Hacking | 10% | Not here | **Gap** |
| 8. Cloud Computing | 5% | Not here | **Gap** |
| 9. Cryptography | 5% | cyber-forge Weeks 4 to 6 | Partly |

The weights add up to 101%, because the official document rounds them. IoT means Internet of Things, and OT means Operational Technology.

## What the map shows

1. **Your strong side:** scope, recon, reading results, reporting, and AI security.
2. **Your biggest gap:** attacks on web applications and systems. That is where practice sites help most.
3. **A sensible order:** Security+ SY0-801 first, PenTest+ second. Before you book PenTest+, check if a new version has been announced.

A certificate opens the door to the interview. The repos, the reports and the write-up are what you talk about inside.

## Official pages

- [Security+ V8 (SY0-801)](https://www.comptia.org/en-us/certifications/security/v8/)
- [PenTest+ V3 (PT0-003)](https://www.comptia.org/en/certifications/pentest/v3/)
- [CEH exam blueprint 5 (PDF)](https://cert.eccouncil.org/wp-content/uploads/2024/04/CEH-Exam-Blueprint-v5.pdf)
