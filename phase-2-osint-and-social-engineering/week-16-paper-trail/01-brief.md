# Week 16 · Paper trail: Brief

_5-minute read. Then go to `02-run.md`. This is the Phase 2 exam._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [The case](#the-case)
- [The terrain: who published what, and why](#the-terrain-who-published-what-and-why)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
Eight small public facts about one company. Each is harmless. **Together** they make a perfect story for a thief.

![Small facts join into one believable story, and where to break it](img/chain.svg)

> 👉 **[Visual recap](visual-lesson.html)**: the method in six steps, quick patterns and the words. It does not contain the answers. Open it in a browser or with VS Code Live Preview.

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## The case
**NorthGate Office Supplies** is invented, and so is everybody in it. You have only what the public has: a website, a job advert, some posts, a forum question, a photo, a price list, DNS records and a certificate log. The owner asks you two things:

1. What can a stranger learn about us?
2. What should we change, and what can we **not** take back?

## The terrain: who published what, and why

| Source | Published by | With a good reason |
| --- | --- | --- |
| Job advert | human resources | to find the right person |
| Team page | marketing | to look friendly |
| Posts | marketing | to be seen |
| Forum question | an engineer | to solve a problem at night |
| Photo, price list | sales | to inform customers |
| DNS, certificates | the internet needs them | technical |

Nobody made a mistake on purpose. **Nobody saw the whole picture.** That is the real finding, and it is your job to be the one who sees it.

## Networking analogy
It is **correlation** in a monitoring system. One link flap is noise. A link flap, a high CPU and a new neighbour in the same minute is an incident. An attacker correlates your public events in the same way.

## What you'll do this week
- Find eight facts, with the tools from Weeks 12 to 15 and with your eyes.
- Join them into a chain, and find the cheapest place to break it.
- Fix a copy of the material, and measure what is left.
- Write a one-page policy. That is the Phase 2 deliverable.

## Scope guard
Only the invented company. You will **describe** how an attacker could use the facts, so that you can stop it. You will not write a message or a phone script for the attacker. If you want to do this for a real company, you need its written permission first.
