# Week 6 · Nmap Scripting Engine (NSE) — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why it works (the mechanism)](#why-it-works-the-mechanism)
- [The safety ladder (read this before you run anything)](#the-safety-ladder-read-this-before-you-run-anything)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
A port scan tells you a door is **open**; NSE (Nmap Scripting Engine) **knocks and asks questions** — it runs small scripts against the open port to pull titles, headers, methods, hidden paths, and even vulnerabilities, turning "80 is open" into "80 is Apache serving DVWA with these methods and these missing security headers."

![A script's path from open port to access log](img/nse-request-path.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why it works (the mechanism)
After nmap finds an open port, it can hand that port to a **script**: a small program (written in **Lua**) with a *rule* that says "I apply to any open `http` port." When the port matches, the script opens a **real connection** and speaks the actual protocol — sends an HTTP `GET`, reads the response, and reports what it found. So NSE is not more port-scanning; it's **automated service interrogation** layered on top of the scan. Crucially, these scripts make **full, completed connections** (like `-sT`, not `-sS`) — they *have* to, because you can't ask HTTP a question over a half-open socket. That makes NSE powerful *and* loud.

## The safety ladder (read this before you run anything)
NSE scripts are grouped into **categories**, and the category tells you how aggressive a script is:

| Category | What it does | Safe on a target you own? |
| --- | --- | --- |
| `safe` | only reads, won't crash or change the target (titles, headers, robots.txt) | always |
| `default` (`-sC`) | the curated "run these by default" set — almost all `safe` | yes |
| `discovery` | actively enumerates (paths, services) — more requests, still read-only | yes, but noisier |
| `version` | drives `-sV` service/version detection | yes |
| `vuln` | checks for specific known vulnerabilities | yes on *your* lab; know what each does |
| `intrusive` / `brute` / `exploit` / `dos` | may change state, guess passwords, exploit, or crash | **only** with explicit authorisation; never casually |

Rule for this range: `safe`/`default`/`discovery` freely on your own `cr-*` targets; anything `intrusive`/`exploit`/`brute`/`dos` — **read what it does first** (`--script-help`) and run only because the target is yours. This *is* your Week 1 ROE, applied to tooling.

## Networking analogy
It's the jump from a **reachability check** to a **capability query**. You already do this on network elements: a ping says the box is up; a NETCONF `<get>` against a YANG model asks *what it is and what it supports*. NSE is the `<get>` of port scanning — a port being open is the ping; the script is the structured query that returns the device's actual capabilities.

## What you'll do this week
- Run the **default scripts** (`-sC`) against `cr-dvwa` and read what they reveal.
- Run **targeted** scripts and **category** selections (`--script http-enum`, `--script "http-* and safe"`), and **watch on the wire** that a script makes a *real* HTTP request — the W5 half-open is gone.
- Learn to **inspect a script before running it** (`--script-help`), see how **loud** NSE is from the defender's side (the `Nmap Scripting Engine` user-agent in the access log), and map each finding back to the request that produced it. ATT&CK: [T1595.002 Active Scanning: Vulnerability Scanning](https://attack.mitre.org/techniques/T1595/002/).
- **Climb the blast-radius ladder** (Part D): run the `vuln` category on your own DVWA, and learn which aggressive categories (`brute`/`exploit`/`dos`) you *read first and defer* to their proper phases instead of firing in a recon week.

## Scope guard
Targets: your own `cr-dvwa` / `cr-juice` on `cr_range_net`, scripted from `cr-attacker`. All yours. No `intrusive`/`exploit` scripts against anything you don't own.
