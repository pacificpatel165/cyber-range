# Week 7 · Service enumeration drill — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [The terrain: the enumeration funnel](#the-terrain-the-enumeration-funnel)
- [Scanning vs enumeration (the distinction that matters)](#scanning-vs-enumeration-the-distinction-that-matters)
- [The one habit this week drills: `-sV` on *every* non-standard port](#the-one-habit-this-week-drills--sv-on-every-non-standard-port)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
Scanning told you **which doors are open** (W5) and a script can **ask one question** (W6); **enumeration** is the disciplined habit of turning *every* open port into a **full profile** — exact software, version, methods, hidden paths, tech stack — so you know precisely what you're facing before you touch it.

![What ppp, ppp? and http tell you, and what to do next](img/service-labels.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## The terrain: the enumeration funnel
Enumeration is a funnel — each stage narrows "something is there" into "here is exactly what it is." Know which stage you're in:

```
IP is up                    ← host discovery         (W4/W5)
  └─ which PORTS are open?   ← port scan   -p-        (W5)
       └─ what SERVICE + VERSION?  ← -sV               (W5/W7)   ← the stage most people skip
            └─ what does that service REVEAL?  ← NSE, whatweb, curl   (W6/W7)
                 └─ a written PROFILE you can act on   ← this week's output
```

Every step down the funnel = less guessing, more fact. The deliverable isn't a scan, it's a **profile**.

## Scanning vs enumeration (the distinction that matters)
- **Scanning** answers *"what's there?"* — a list of open ports.
- **Enumeration** answers *"what exactly is it, and what does it expose?"* — versions, HTTP methods, directories, tech stack, banners, usernames.
Enumeration is where an engagement's real findings come from; scanning just points you at what to enumerate.

## The one habit this week drills: `-sV` on *every* non-standard port
You saw it yourself in W6: `nmap -p 3000 --script http-* cr-juice` returned **nothing**, because without `-sV` nmap guessed port 3000 was `ppp` (its default name), so the HTTP scripts' `portrule` never matched. On anything but 80/443, enumeration starts with `-sV`.

**But a caveat you'll hit in A2:** `-sV` *probes* the port, yet nmap can't always *name* a modern app — you may see **`3000/tcp open ppp?`** (the `?` = "probed but unrecognised"). When nmap can't identify a service, its `http-*` scripts **still skip**, so you pivot to HTTP-native tools (`whatweb`, `curl`, `nikto`) that don't need nmap's label. The real habit: **`-sV` first, but never depend on nmap naming everything.**

## Networking analogy
This is **inventory before change** — exactly your discipline on a managed network. You never push a NETCONF edit without first doing a `<get>` of the device's capabilities, model, and running config. Enumeration is that `<get>`: build the accurate inventory of what the target *is and supports* before you act on it.

## What you'll do this week
- Sweep **all** ports (`-p-`), then **`-sV`** them — and see `3000/ppp` become `3000/ppp?`: probed, but not recognised.
- Enumerate the HTTP services with layered tools — `whatweb` (tech fingerprint), targeted NSE, `curl -I`, `robots.txt` — and see each tool add a different fact.
- Assemble a **structured service profile** per target (the raw material W10 will automate), and note how loud enumeration is from the defender's side. ATT&CK: [T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/).

## Scope guard
Targets: your own `cr-dvwa` / `cr-juice` on `cr_range_net`, enumerated from `cr-attacker`. All yours. Nothing else.
