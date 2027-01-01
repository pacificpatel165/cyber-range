# Week 1 · Scope & rules of engagement — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why it matters (the mechanism)](#why-it-matters-the-mechanism)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
Before you touch a single tool, you decide **what you're allowed to attack** and write it down — because the only difference between a penetration tester and a criminal is authorisation.

![One question before every command: is it on my list?](img/scope-gate.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why it matters (the mechanism)
Every offensive action — a port scan, a login brute-force, an exploit — is, stripped of context, the same packet whether it's a sanctioned test or a crime. What makes it legal is a **scope**: a written statement of which systems you may test, by whom it's authorised, and for how long. In the United Kingdom that line is the Computer Misuse Act; in India it's the Information Technology Act, 2000 (Section 43 and 66). The scope is your evidence that you stayed on the right side of it. A professional *always* works to one, even in a home lab, because the habit is the control.

## Networking analogy
You already think in terms of a **management plane that must be explicitly permitted** — a NETCONF (Network Configuration Protocol) write is gated by NACM (NETCONF Access Control Model) rules that say which user may touch which data node. A scope is the same idea for your own actions: an allow-list of targets, and everything not on it is implicitly denied.

## What you'll do this week
- Create the `Cyber-Range` repo locally (you'll push it to GitHub yourself).
- Write your reusable **Rules of Engagement (ROE)** and a **scope template** you'll copy into every engagement.
- Learn the one-line scope-guard habit that opens every `02-run.md`.

## Scope guard
This week attacks nothing. It's pure writing and repo setup — the safest week in the whole range, and the one that keeps all the others legal.
