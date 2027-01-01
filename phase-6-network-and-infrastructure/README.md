# Phase 6: Network and infrastructure (Weeks 49 to 60)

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
| **VM** | Virtual Machine |
| **Privilege escalation** | Going from a normal user to an administrator |
| **Lateral movement** | Going from one machine to the next |
| **Active Directory** | Microsoft's system for users and computers in a company |

## Topics

Learn both columns. Companies pay for the right one.

| Week | Topic | Learn the defence with it | Done |
| --- | --- | --- | --- |
| 49 | Lab: Metasploitable 2 as a VM, host-only network | Snapshots and isolation | |
| 50 | Weaknesses in common services (file sharing, remote login, mail) | Closing services, hardening | |
| 51 | Metasploit: what it is and how it is organised | What it leaves in logs | |
| 52 | Linux privilege escalation | File rights, sudo rules, patching | |
| 53 | Windows privilege escalation | Least privilege, updates | |
| 54 | Attacks inside a local network | Switch protection, see cyber-forge Week 14 | |
| 55 | Pivoting and tunnelling | Segmentation, outgoing filters | |
| 56 to 57 | Active Directory basics and common weaknesses | Tiered administration, strong service accounts | |
| 58 | Wireless security | WPA3, guest networks | |
| 59 | Cloud and container weaknesses | Identity rights, image scanning | |
| 60 | Detection review | Host logs, network alerts, a timeline | |

## Where to learn

| Place | Use it for |
| --- | --- |
| [TryHackMe, Jr Penetration Tester path](https://tryhackme.com/path/outline/jrpenetrationtester) | most rows. The first rooms are free, the full path needs a paid plan |
| Hack The Box Academy | a second explanation when you are stuck |
| [MITRE ATT&CK](https://attack.mitre.org/) | the detection and mitigation part of each technique |

Use the same routine as in Phase 3: [every sitting](../phase-3-web-and-burp/README.md#every-sitting).

## Rules

- Metasploitable must stay on a **host-only** network. Wireless practice: only your own access point, never a neighbour's.
- Only targets you own, or platforms that allow it. See [roe.md](../phase-0-range-setup/week-01-scope-and-rules/roe.md).
- Write your own words. Do not copy lessons or lab solutions into this public repo.

## When is it done?

- [ ] Each topic has five short answers in notes.md.
- [ ] I can explain three topics and their fixes aloud, without notes.
- [ ] The deliverable `infra-attack-lab/` exists: a diagram of your lab, three findings with fixes, and the alert that catches each one.
