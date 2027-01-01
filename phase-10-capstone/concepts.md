# Phase 10: Capstone, the concepts

Read this first, then practise. Topic list and places to learn: [README.md](README.md). Facts checked on 1 January 2027.

The capstone has no new theory. It shows that you can do the whole job in order, and explain it.

---

## Contents

- [The project in one picture](#the-project-in-one-picture)
- [Week 73: Scope and rules](#week-73-scope-and-rules)
- [Week 74: Attack surface](#week-74-attack-surface)
- [Weeks 75 and 76: Findings](#weeks-75-and-76-findings)
- [Week 77: Did the defence notice?](#week-77-did-the-defence-notice)
- [Week 78: The report](#week-78-the-report)
- [Week 79: Repair and retest](#week-79-repair-and-retest)
- [Week 80: Five minutes](#week-80-five-minutes)
- [Interview questions](#interview-questions)

---

## The project in one picture

| Step | Week | Question | Output |
| --- | --- | --- | --- |
| Agree | 73 | What may I test? | One-page rules |
| Look | 74 | What is visible? | Attack surface list |
| Test | 75, 76 | What is weak? | Findings with evidence |
| Detect | 77 | Did we notice? | Detection table |
| Tell | 78 | What should they do? | Report |
| Prove | 79 | Is it repaired? | Before and after |
| Explain | 80 | Can I tell it in five minutes? | Talk |

## Week 73: Scope and rules

Invent a small company that runs in your own lab. Write down: targets, forbidden actions, dates, contact person, data handling, and when to stop. Use [roe.md](../phase-0-range-setup/week-01-scope-and-rules/roe.md) as a start.

**Good size:** one web application, one API, two machines, one log system. A small finished project beats a large open one.

## Week 74: Attack surface

Make one table: everything that can be reached, who needs it, and who owns it. Your [recon-toolkit/](../recon-toolkit/README.md) gives you the first draft. Each line without an owner is already a finding.

## Weeks 75 and 76: Findings

Use weaknesses in **your own** app and machines. For each one, keep evidence at once: the time, the request or command, and the answer. Evidence collected later is often incomplete.

Write down what you tested **without** a result, too. "Tested, nothing found" is useful information.

## Week 77: Did the defence notice?

| Action | Time | Log entry? | Alert? | What I added |
| --- | --- | --- | --- | --- |
| Port scan | | | | |
| Many failed logins | | | | |
| Access to another user's object | | | | |

This is the half that most beginners' projects do not have. It connects cyber-range with cyber-forge.

## Week 78: The report

Use the [report template](../reporting-kit/report-template.md). Aim for five to eight pages. Ask one person without a technical job to read the summary.

## Week 79: Repair and retest

Change **one thing at a time**, then test again. Show both results side by side, as you did in Week 10. Test also that normal use still works: a repair that breaks the shop will be removed.

## Week 80: Five minutes

1. **The problem** (30 seconds): what the company does and what could go wrong.
2. **What I did** (1 minute): scope and method.
3. **One finding** (2 minutes): cause, evidence, repair, proof.
4. **Detection** (1 minute): what the logs showed.
5. **What I would do next** (30 seconds).

Then let someone ask you "why?" five times. Prepare one honest answer about a mistake: you have a good one, a prompt warning that looked helpful and turned out to be too weak.

**Your special story:** you built network management for real devices for many years. Few people who can read a scan report also know NETCONF, YANG and Layer 2 from the inside. Choose a capstone where this is visible, for example the security of a network management system.

## Interview questions

<details><summary>What would you do differently next time?</summary>

Prepare a true answer from your own project. Name one thing you learned and what you changed because of it.
</details>

<details><summary>What did you not test?</summary>

Say it openly, with the reason: time, scope or missing skill. A tester who knows the limits of the work is trusted more.
</details>
