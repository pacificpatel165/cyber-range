# Session 3 · Stand up the practice targets — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why this is the highest-value setup session](#why-this-is-the-highest-value-setup-session)
- [The two targets](#the-two-targets)
- [Networking analogy](#networking-analogy)
- [What you'll do this session](#what-youll-do-this-session)
- [Scope guard](#scope-guard)

---

## The idea in one line
Deploy the two web targets you'll attack for the next several phases — **DVWA** and **OWASP Juice Shop** — on an isolated network, and *prove* they're both reachable and caged.

## Why this is the highest-value setup session
Every web phase (3, 4, 5) attacks these two apps. Standing them up once, correctly isolated, means you never again spend keyboard time on setup — you just `range-up.sh` and go. And proving the isolation now is what lets you attack freely later without ever worrying you've leaked onto a real network.

## The two targets
- **DVWA (Damn Vulnerable Web Application)** — a deliberately broken PHP app with a difficulty slider (low/medium/high). The classic teaching sandbox: one vulnerability per page, clearly labelled. Great for *seeing* a vuln in its simplest form.
- **OWASP Juice Shop** — a modern JavaScript single-page application riddled with realistic bugs and a built-in **scoreboard** that tracks which challenges you've solved. Closer to a real app; great for *hunting*.

## Networking analogy
Binding the published port to `127.0.0.1` is a **loopback-only management interface**: the service is reachable from the box itself but advertised on no other interface, so nothing on the LAN can route to it — exactly the "management plane on a dedicated, non-routed address" discipline you'd design into a network element. (Tempting as it looks, `internal: true` is the wrong tool here — it would wall off the *inbound* path too and make the app unreachable; see the diagram and `05-deep-dive.md`.)

![Three network designs and what each does to reachability vs egress](img/range-networks.svg)

## What you'll do this session
- Bring both targets up with one command.
- Prove (1) you can reach them from the host and (2) they're bound to `127.0.0.1` only, so your LAN / employer network **cannot** reach them.
- Initialise DVWA's database and log in; open Juice Shop's scoreboard.
- Take your first look around (that's `03-hunt.md`).

## Scope guard
Targets: `DVWA` and `Juice Shop`, running on your own host, bound to `127.0.0.1`. Both are yours. Nothing else is in scope.
