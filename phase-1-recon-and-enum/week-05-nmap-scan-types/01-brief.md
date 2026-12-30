# Week 5 · Nmap scan types & timing — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why it works (the mechanism — you already know this half)](#why-it-works-the-mechanism--you-already-know-this-half)
- [The scan types you'll use, and the trade-off](#the-scan-types-youll-use-and-the-trade-off)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
A port scan is just **the start of a TCP handshake, done deliberately and read for its answer** — the target's own reply (SYN-ACK, RST, or silence) tells you whether a port is open, closed, or filtered.

![How four replies become open, closed or filtered](img/port-states.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why it works (the mechanism — you already know this half)
You know the TCP three-way handshake cold: `SYN → SYN/ACK → ACK`. A scanner weaponises the *first move* and listens to the *reply*:

| You send | Target replies | Port state | Why |
| --- | --- | --- | --- |
| `SYN` | `SYN/ACK` | **open** | a service is listening and willing to continue |
| `SYN` | `RST` | **closed** | nothing listening; the kernel refuses |
| `SYN` | *(nothing)* | **filtered** | a firewall silently dropped it — no reply at all |

That one table is the whole of port scanning. Everything else (scan *types*) is just **how far into the handshake you go** and **which packets you craft**.

## The scan types you'll use, and the trade-off
- **`-sS` SYN / "half-open":** send SYN, read the reply, then send `RST` to tear down *before* the handshake completes. The connection is never fully established. Faster, and historically "stealthier" (older logging only recorded completed connections). Needs **raw sockets** → root / `NET_RAW` (your attacker box has it).
- **`-sT` TCP connect:** ask the OS to `connect()` fully — a complete `SYN → SYN/ACK → ACK`. No special privilege needed, but it completes the handshake, so the service/app is more likely to **log** it.
- **`-sU` UDP:** no handshake exists in UDP, so "open" is inferred from *silence* and "closed" from an ICMP port-unreachable. Slow and ambiguous — but some critical services (DNS, SNMP) are UDP-only, so you can't skip it.

## Networking analogy
It's exactly the **management-plane probe** mindset you've lived in: you send a crafted control packet and classify the device by its response. SYN scan is a half-open probe you abort on purpose; connect scan is a full session you then drop. Same instinct as poking a NETCONF/SSH port to see if the management plane answers.

## What you'll do this week
Scan your own `cr-dvwa`/`cr-juice` from the attacker box, **watch the SYN/SYN-ACK/RST on the wire with tshark**, compare `-sS` vs `-sT` vs `-sU`, learn what timing (`-T0`–`-T5`) actually changes, and save machine-readable output for automation later. ATT&CK: [T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/).

## Scope guard
Targets: your own `cr-dvwa` / `cr-juice` on `cr_range_net`, scanned from `cr-attacker`. All yours. Nothing else.
