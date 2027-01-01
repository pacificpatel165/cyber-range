# Week 11 · Mystery box: Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why an unknown target](#why-an-unknown-target)
- [What you know about it](#what-you-know-about-it)
- [The terrain: two questions for every door](#the-terrain-two-questions-for-every-door)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
A target you have **never seen**, five hidden flags, and only the skills from Weeks 5 to 10. This is the Phase 1 exam.

![The loop: look, ask, record, and what to try when you are stuck](img/stuck-map.svg)

> 👉 **[Visual recap](visual-lesson.html)**: the method in six steps, quick patterns and the words. It has no spoilers. Open it in a browser or with VS Code Live Preview.

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why an unknown target
You know DVWA (Damn Vulnerable Web Application) and Juice Shop well by now, so you also know what to expect. Real work is different: nobody tells you what is running, or when you are done. This week trains the part that no tool does for you: **deciding what to look at next**.

## What you know about it

| Fact | Value |
| --- | --- |
| Name on the lab network | `cr-mystery` |
| Story | A small office gateway called NorthGate |
| Flags | 5, each like `CR{some_words}` |
| Passwords to guess | None. No login is needed for any flag |
| Exploits needed | None. Everything is open to anyone who looks properly |
| Spoilers | `labs/mystery/box.py` and `test_mystery.py`. Do not open them yet |

## The terrain: two questions for every door

| Layer | Question 1: is it there? | Question 2: what does it say? |
| --- | --- | --- |
| TCP (Transmission Control Protocol) | which ports are open? | what does the program send when you connect? |
| UDP (User Datagram Protocol) | which ports are open? | does it answer a correct question? |
| HTTP (HyperText Transfer Protocol) | which paths exist? | what is in the headers, and in the page? |

Your toolkit asks most of these. It does not ask all of them. Look at the "Limits" part of its README before you start.

## Networking analogy
You join a company and find an unlabelled box in the rack. No manual, and nobody remembers it. You would check every interface, see what each service says, and write it all down **before** you touch anything. That is exactly this week.

## What you'll do this week
- Warm up: five small tasks from memory.
- Find the five flags, and write each one as a finding with evidence and a fix.
- **Retest:** the owner says "all fixed". Check if that is true.
- See your own scan from the owner's side.
- Close Phase 1.

## Scope guard
Only `cr-mystery`, on your own lab network. It publishes no ports, so nothing outside your lab can reach it. It runs as an ordinary user with a read-only disk, and it holds no real data.
