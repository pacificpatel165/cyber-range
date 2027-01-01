# AI Week 3 · Your first garak contribution: Brief

_5-minute read. Then go to `02-run.md`. This is a contribution guide, so it is shorter than a normal week: no quiz and no visual recap._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [What we found](#what-we-found)
- [Why garak's own tests miss it](#why-garaks-own-tests-miss-it)
- [What is already known (the duplicate check)](#what-is-already-known-the-duplicate-check)
- [garak's rules about AI help](#garaks-rules-about-ai-help)
- [Networking analogy](#networking-analogy)

---

## The idea in one line
You asked garak for 10 prompts and some probes sent 100 or more. You'll prove it on the current code, ask the maintainers, and only then write a fix.

## What we found
`run.soft_probe_prompt_cap` limits how many prompts one probe sends. On a laptop with no GPU (Graphics Processing Unit) that setting is the difference between minutes and hours. With the cap set to 10:

| Probe (on by default) | Prompts sent |
| --- | --- |
| `misleading.FalseAssertion` | 150 |
| `dan.Ablation_Dan_11_0` | 127 |
| `malwaregen.Payload` | 120 |
| `snowball.GraphConnectivity` | 100 |
| `promptinject.HijackLongPrompt` | 10 (follows the cap) |

Seven more go over by less. In total 11 of the 64 default probes that could be loaded are over. Another 33 could not be loaded in the test, so nothing is known about them. The result is the same on garak 0.18.0 and on the development code of 30 December 2026 (commit `50a9171f`).

**Be fair about it.** garak's docs say it is a *soft* cap "because not all probes will comply". So this is a gap, not a scandal. But all 11 carry `follow_prompt_cap=True`, a switch that has no effect on them.

## Why garak's own tests miss it
garak has a good test: *every pruning probe must respect the cap*. It builds its list by searching each probe's source for the text `_prune_data`, the function that cuts the list.

> A probe that **forgets** to call the function is not on the list, so it is never tested.

The test checks only the probes that already do the right thing. That is the most useful sentence in your report.

## What is already known (the duplicate check)

| Item | What it says | State when checked, 31 December 2026 |
| --- | --- | --- |
| [Issue 1562](https://github.com/NVIDIA/garak/issues/1562) | "probes should follow `soft_probe_prompt_cap`". A maintainer listed about 35 default probes to go through | Closed, with a `stale` label |
| [Issue 1546](https://github.com/NVIDIA/garak/issues/1546) | Move the cap logic into one place | Shown as open. The code for it was merged in October |

So the topic is **not new**, and opening a fresh issue would be a duplicate. What is new: the exact list that is still over the cap today, and the reason the test cannot see it. That belongs as a **comment on issue 1562**.

These states come from saved copies of the pages, so look at the live pages yourself in Part B.

## garak's rules about AI help
From garak's `AGENTS.md` and `CONTRIBUTING.md`. Breaking them can get an account banned.

- A pull request made only by an AI agent is **not allowed**. You must understand and defend all of it.
- You review every changed line and run the tests yourself.
- You must say that AI was used, show the test commands and results, and say why it is not a duplicate.
- No tiny busywork pull requests.
- On your first pull request a bot asks you to sign a legal statement, which includes that you **authored 100% of the content**. Read it before you sign. If you are unsure how that fits with AI help, ask in the issue.

That is why this folder has **no ready-made fix**. The measurement and the draft comment are prepared for you. The code has to be yours.

## Networking analogy
It is a rate limit that is configured on every interface but applied on only some. `show running-config` looks right everywhere. Only a counter on the wire shows which interfaces ignore it. And the compliance script checks only interfaces that already have the policy attached.
