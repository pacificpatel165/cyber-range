# Week 15 · Phishing triage: Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why it works on clever people](#why-it-works-on-clever-people)
- [The terrain: what a trap is made of](#the-terrain-what-a-trap-is-made-of)
- [Two kinds of mail, two defences](#two-kinds-of-mail-two-defences)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
Phishing attacks a **person**, not a computer. You'll sort six mails, and meet the one that no tool can catch.

![Three questions that sort a suspicious mail](img/triage-tree.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why it works on clever people
Social engineering uses normal, good behaviour: being helpful, being quick, respecting the boss. It is not about being stupid. Experts fall for it on a busy Monday. So the defence cannot be "be careful". It must be a **habit** and a **rule** that work on a bad day.

## The terrain: what a trap is made of

| Part | What it does | Where you see it |
| --- | --- | --- |
| Pretext | a believable story | the text |
| Identity | who it claims to be | display name, From, Reply-To |
| Pressure | stops you from thinking | "today", "confidential", "the boss" |
| Hook | what you should do | a link, a file, a payment, a code |
| Technical traces | what really happened | headers, link targets, check results |

The same parts are in other channels: **vishing** (voice calls), **smishing** (text messages) and **quishing** (QR codes).

## Two kinds of mail, two defences

| | A fake identity | A real, stolen account |
| --- | --- | --- |
| Example | `northqate.example` | a supplier's true mailbox |
| SPF, DKIM, DMARC | often fail, or pass for a look-alike name | **all pass** |
| A tool can find it | often | **no** |
| What stops it | technical checks and trained eyes | **calling back on a number you already have** |

## Networking analogy
Authentication is not authorisation. A valid login proves **which account** is speaking. It does not prove that the request is right. In the network you solve this with a second control for dangerous commands. For payments it is the call back.

## What you'll do this week
- Sort six mails by eye, then with a tool, and compare.
- Look at one from your own spam folder, safely.
- Write the two rules that catch what the tool cannot.

## Scope guard
You only **read and sort**. You will not write, send or host a phishing message, not even for a test. A phishing test in a company needs written permission from management and legal advice. All six samples are invented, with names that can never be real sites.
