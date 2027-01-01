# Phase 4: Automation and vulnerability scanning, the concepts

Read this first, then practise. Topic list and places to learn: [README.md](README.md). Facts checked on 1 January 2027.

---

## Contents

- [Week 25: How scanners work, and where they are blind](#week-25-how-scanners-work-and-where-they-are-blind)
- [Week 26: Web server scanning](#week-26-web-server-scanning)
- [Week 27: Template-based scanning, and what to fix first](#week-27-template-based-scanning-and-what-to-fix-first)
- [Week 28: Fuzzing](#week-28-fuzzing)
- [Week 29: False alarms, and one report from many tools](#week-29-false-alarms-and-one-report-from-many-tools)
- [Interview questions](#interview-questions)

---

## Week 25: How scanners work, and where they are blind

A scanner asks a system many known questions and compares the answers with a list. It works like a network audit script: fast, patient, and only as good as its list.

| It finds well | It misses |
| --- | --- |
| Old versions with a known weakness | A weakness nobody has published |
| Missing headers, default pages, open folders | Wrong business rules, such as a negative price |
| Weak encryption settings | One customer reading another customer's order |

**The three numbers on every finding**

| Number | Question it answers |
| --- | --- |
| **CVE** | Which known weakness is it? |
| **CVSS** | How bad could it be, from 0 to 10? |
| **EPSS** (Exploit Prediction Scoring System) | How likely is it that someone will use it in the next 30 days? |

Also check the **KEV** list (Known Exploited Vulnerabilities, from the American agency CISA). If a weakness is on it, attackers already use it.

> **Version is not proof.** Linux distributions often repair an old version without changing its number. This is called a backport. So "Apache 2.4.25 is old" is a question, not yet a finding.

## Week 26: Web server scanning

These tools look at the server around the application: headers, default files, old versions, risky methods.

- **Passive** checks only read normal answers. They are low risk.
- **Active** checks send test input. They can create junk data, lock accounts or slow the server. They need written permission and an agreed time.

**Defence:** remove default pages, turn off directory listing (you did this in Week 10), send security headers, and hide versions *after* patching, not in place of it.

**In the logs:** hundreds of 404 answers from one address in a minute. Your `who_scanned.py` looks for that pattern.

## Week 27: Template-based scanning, and what to fix first

A template is a small file that describes one check: the request, and what in the answer proves the problem. Teams like templates because they can read them, review them and keep them in Git.

**Fix order.** Sorting by CVSS alone is a common mistake. Ask in this order:

1. Is it being used by attackers now (KEV)?
2. Can the internet reach it?
3. What does the system hold or control?
4. How likely is use (EPSS), and how bad (CVSS)?

A 7.5 on a public login page comes before a 9.8 on a switched-off test machine.

## Week 28: Fuzzing

Fuzzing means sending many unexpected inputs and watching for odd answers. You know it from protocol testing: a device gets malformed packets, and you watch for a crash.

| Signal | What it may mean |
| --- | --- |
| Error 500 | Input reached code that did not expect it |
| Much slower answer | Heavy work, or a missing limit |
| Different length | A different path in the code |
| Crash or restart | Memory handling problem, in C or C++ programs |

**Defence:** check type, length and range at the entrance, set limits on size and rate, and fuzz your own parsers in CI before others do.

## Week 29: False alarms, and one report from many tools

| Word | Meaning |
| --- | --- |
| False positive | The tool says "problem", and there is none |
| False negative | There is a problem, and the tool is silent. This one is worse |

**A pipeline in five steps:** collect, put into one format, remove duplicates, confirm by hand, rank. Your `recon-toolkit/` already does the first two and the comparison between two scans.

**Scanning in CI:** start by reporting only. Block a build only for new, serious and confirmed findings. If you block for everything, the team will switch the scanner off.

**Practice you can do today:** take your saved `cr-dvwa` report. For each finding, write *confirmed*, *false alarm* or *not checked*, with the evidence.

## Interview questions

<details><summary>A scanner reports 400 findings. What do you do first?</summary>

Remove duplicates, check which systems are public, and compare with the KEV list. Confirm the top few by hand. Then give each one an owner and a date. I would not send 400 lines to the developers.
</details>

<details><summary>The scan is clean. Is the application secure?</summary>

No. The scanner found nothing it knows. It cannot judge access rules or business logic. Those need a person, a design review and tests.
</details>
