# Week 9 · Passive recon / DNS / subdomains — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why this week is different (read this first)](#why-this-week-is-different-read-this-first)
- [The ROE line: passive vs active (the distinction that keeps you legal)](#the-roe-line-passive-vs-active-the-distinction-that-keeps-you-legal)
- [The terrain: where a domain's public records live](#the-terrain-where-a-domains-public-records-live)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
**Passive recon** maps a target's internet footprint — domains, subdomains, IPs, hosting, emails, exposed services — **without ever sending a packet to the target**, by reading the public records *third parties* keep about it (registrars, DNS, certificate logs, search engines, archives).

![Where passive reconnaissance becomes active](img/passive-vs-active.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why this week is different (read this first)
Everything before W9 was **active** — you connected to `cr-dvwa`/`cr-juice` and they saw you. But your isolated range has **no public footprint**: no registered domain, no DNS zone, no subdomains, no certificates. So passive recon can't be *done to* the range — there's nothing public to read. This week therefore teaches the **techniques against real public data sources**, which is safe because passive recon **never touches the target** — you only query third parties. You'll practice on safe example domains and a `TARGET` you set to a domain **you own or are explicitly authorised to test**.

## The ROE line: passive vs active (the distinction that keeps you legal)
| Passive (reads *third-party* records — no packet to the target) | Active (touches the target's infrastructure) |
| --- | --- |
| `whois` (registrar), `dig` a *public resolver*, **crt.sh** (certificate logs), search engines, Wayback | **DNS zone transfer (AXFR)** against *their* nameserver, **brute-forcing subdomains** that resolve+probe, port scans |
| Target's logs show **nothing** | Target (or their DNS host) can **see and log** you |

Passive is lawful against any domain because you're reading public records others publish. The moment you query *the target's own* nameserver (AXFR) or brute-force-and-probe, you've crossed into active — do that only inside your ROE scope.

## The terrain: where a domain's public records live
A target isn't one box — it's an **iceberg of public records** scattered across systems the target doesn't fully control:

```
TARGET domain (example.com)
  ├─ Registrar / WHOIS      → who registered it, when, contacts, nameservers
  ├─ DNS (public)           → A/AAAA (IPs), MX (mail), NS (nameservers), TXT (SPF/verification), CNAME
  ├─ Certificate Transparency → every TLS cert ever issued → leaks SUBDOMAINS (crt.sh)
  ├─ Search engines / dorks → indexed pages, exposed files, logins
  └─ Wayback / archives     → old pages, removed endpoints, historical structure
```

Each source is a different third party. You assemble them into a picture of the target's attack surface — before the target knows you exist.

## Networking analogy
It's **out-of-band inventory**. You never log into the device; you reconstruct its config from the **NMS database, the registry, the asset system** — records *about* it held elsewhere. A WHOIS record is the asset tag; DNS is the routing table someone published; certificate logs are the serial-number registry. You build the inventory from the paper trail, not by touching the kit.

## What you'll do this week
- **WHOIS + DNS:** read a domain's registration and resolve its record types (`A`, `MX`, `NS`, `TXT`) with `dig` — and see why each matters.
- **Subdomains, passively:** pull a domain's subdomains from **Certificate Transparency** (`crt.sh`) via `curl`+`jq` — the single best passive source — and aggregate OSINT with `theHarvester`.
- **The active line:** *attempt* a DNS zone transfer (`AXFR`) to understand why it's active (and usually refused), and note how nearly-invisible passive recon is to a defender. ATT&CK: [T1596 Search Open Technical Databases](https://attack.mitre.org/techniques/T1596/), [T1590 Gather Victim Network Information](https://attack.mitre.org/techniques/T1590/).

## Scope guard
Mechanics on IANA's example domains (`example.com`, `iana.org`) — safe by design. For real footprint, set `TARGET` to a domain **you own or have written authorisation to test** (or a public bug-bounty scope). Passive queries read third-party records; never run **active** steps (AXFR, brute-force) against anything outside your ROE.
