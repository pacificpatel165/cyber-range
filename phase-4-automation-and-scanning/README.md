# Phase 4: Automation and vulnerability scanning (Weeks 25 to 29)

**Status: theory ready, no lab.** Start with [concepts.md](concepts.md), then practise at the places below. Keep your own notes in [notes.md](notes.md).

---

## Contents

- [Words used here](#words-used-here)
- [Topics](#topics)
- [Where to learn](#where-to-learn)
- [Rules](#rules)
- [When is it done?](#when-is-it-done)

---

## Words used here

| Word | Meaning |
| --- | --- |
| **CVE** | Common Vulnerabilities and Exposures: the public list of known weaknesses |
| **CVSS** | Common Vulnerability Scoring System: a score from 0 to 10 |
| **Fuzzing** | Sending many unusual inputs to a program to see which ones it handles badly |

## Topics

Learn both columns. Companies pay for the right one.

| Week | Topic | Learn the defence with it | Done |
| --- | --- | --- | --- |
| 25 | How vulnerability scanners work, and where they are blind | Reading a CVE entry and a CVSS score | |
| 26 | Web server scanning (nikto, OWASP ZAP baseline) | Secure headers and server settings | |
| 27 | Template-based scanning (nuclei) | Patch priorities: what to fix first | |
| 28 | Fuzzing: inputs, responses and noise | Input checks and rate limits | |
| 29 | False positives, and one report from many tools | Scanning inside CI (Continuous Integration) | |

## Where to learn

| Place | Use it for |
| --- | --- |
| [TryHackMe, Jr Penetration Tester path](https://tryhackme.com/path/outline/jrpenetrationtester) | vulnerability research and scanning rooms |
| The tools' own documentation | how to read each result |
| Your Week 10 `recon-toolkit/` | the base for your pipeline |

Use the same routine as in Phase 3: [every sitting](../phase-3-web-and-burp/README.md#every-sitting).

## Rules

- Scanners send a lot of traffic. Point them only at `cr-dvwa` and `cr-juice`.
- Only targets you own, or platforms that allow it. See [roe.md](../phase-0-range-setup/week-01-scope-and-rules/roe.md).
- Write your own words. Do not copy lessons or lab solutions into this public repo.

## When is it done?

- [ ] Each topic has five short answers in notes.md.
- [ ] I can explain three topics and their fixes aloud, without notes.
- [ ] The deliverable `vuln-pipeline/` exists: a small script that scans your own lab, removes false alarms and writes one report.
