# Week 8 · Web content discovery — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [The terrain: where hidden content lives, and why it's hidden](#the-terrain-where-hidden-content-lives-and-why-its-hidden)
- [Why `http-enum` wasn't enough (the W7 → W8 bridge)](#why-http-enum-wasnt-enough-the-w7--w8-bridge)
- [The one hard part: telling "found" from "not found"](#the-one-hard-part-telling-found-from-not-found)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
A web app only *links* to a fraction of what it serves; **content discovery** finds the rest — admin panels, backups, `.git`, old files, API endpoints — by **asking for thousands of likely paths from a wordlist** and watching which ones answer.

![An honest 404 compared with a soft 404](img/soft-404.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## The terrain: where hidden content lives, and why it's hidden
A site is not just the pages you can click to. Think of it as an iceberg:

```
LINKED (what a browser shows)        ← crawlable: homepage, nav links, forms
  └─ UNLINKED but present:
       /admin, /backup.zip, /.git/   ← left behind, never linked
       /config.php.bak, /old/        ← forgotten during deploys
       /api, /rest, /metrics         ← machine endpoints, no HTML link
       /ftp, /.env, /robots.txt      ← data & config the app itself reads
```

None of these are in the page's links, so a crawler (and `http-enum`'s small fingerprint list from W7) misses them. **Content discovery brute-forces them into view** with a big wordlist. This is where real attack surface — the forgotten admin page, the exposed backup — usually turns up.

## Why `http-enum` wasn't enough (the W7 → W8 bridge)
`http-enum` checks a **few hundred** known paths from nmap's fingerprint DB. Content discovery runs a **dedicated wordlist of thousands-to-millions** (SecLists), tuned for web paths, with filtering and extensions. It's the difference between "check the usual doors" and "try every key on the ring." On `cr-juice` especially — where nmap couldn't even ID the service — this is the tool that actually maps the app.

## The one hard part: telling "found" from "not found"
The whole skill is **reading the HTTP status + response size** to separate real hits from noise:
- `200 OK` = exists · `301/302` = redirect (often exists) · `403 Forbidden` = **exists but blocked** (still a finding!) · `404` = not there.
- The trap: some apps return **`200` for everything** (a "soft 404" — e.g. Juice Shop's single-page app serves its homepage for any unknown path). Then status alone lies, and you must **filter by response size/words** instead. You'll hit exactly this on `cr-juice`.

## Networking analogy
It's **MIB walking** for the web. On a device you `snmpwalk` an entire OID tree to enumerate every object the agent exposes, including ones no UI shows you. Content discovery walks a *path* tree instead of an *OID* tree — same instinct: don't trust the advertised surface, enumerate the whole namespace and see what responds.

## What you'll do this week
- Run `gobuster` for a fast first directory sweep of `cr-dvwa`, and learn to **read the status codes**.
- Switch to `ffuf` for control — **extensions** (`.php`, `.bak`), **status/size filtering**, and recursion — and hit the **soft-404 problem** head-on against `cr-juice`.
- Pick the right **SecLists** wordlist for the job, find a genuinely hidden path, and note how *loud* a wordlist scan is from the defender's side. ATT&CK: [T1595.003 Active Scanning: Wordlist Scanning](https://attack.mitre.org/techniques/T1595/003/).

## Scope guard
Targets: your own `cr-dvwa` / `cr-juice` on `cr_range_net`, from `cr-attacker`. Wordlist scanning is **loud and high-volume** — only ever against these, never a third party.
