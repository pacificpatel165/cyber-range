# Session 7 · Service enumeration drill — Run (the mission)

> **Scope:** your own `cr-dvwa` / `cr-juice`, from inside `cr-attacker`. Start the range + enter the box first:
> ```bash
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-up.sh
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/attack.sh      # now you're root@attacker
> ```
> Every step runs **inside the attacker box**, where targets resolve by name.

---

## Contents

- [Part A — find everything, then identify it (~12 min)](#part-a--find-everything-then-identify-it-12-min)
  - [A1. Sweep *all* ports, not just the top 1000 (~5 min)](#a1-sweep-all-ports-not-just-the-top-1000-5-min)
  - [A2. The habit: `-sV` turns a guess into a fact (~7 min)](#a2-the-habit--sv-turns-a-guess-into-a-fact-7-min)
- [Part B — enumerate the HTTP services (layer the tools) (~20 min)](#part-b--enumerate-the-http-services-layer-the-tools-20-min)
  - [B1. `whatweb` — the tech-stack fingerprint (~6 min)](#b1-whatweb--the-tech-stack-fingerprint-6-min)
  - [B2. Targeted NSE — now that versions are known (~7 min)](#b2-targeted-nse--now-that-versions-are-known-7-min)
  - [B3. `curl` — read the raw truth yourself (~7 min)](#b3-curl--read-the-raw-truth-yourself-7-min)
- [Part C — turn findings into a profile + the defender's view (~13 min)](#part-c--turn-findings-into-a-profile--the-defenders-view-13-min)
  - [C1. Assemble the service profile (~7 min)](#c1-assemble-the-service-profile-7-min)
  - [C2. Save machine-readable evidence (~3 min)](#c2-save-machine-readable-evidence-3-min)
  - [C3. The defender's view — enumeration is loud (~3 min)](#c3-the-defenders-view--enumeration-is-loud-3-min)
- [What "done" looks like](#what-done-looks-like)

---

## Part A — find everything, then identify it (~12 min)

### A1. Sweep *all* ports, not just the top 1000 (~5 min)
The default scan checks 1000 ports; a service hiding on a high port (like Juice Shop's 3000) would be missed. Enumeration starts with **all 65535**:
```bash
nmap -p- cr-dvwa
nmap -p- cr-juice
```
> ✅ **You should see** `cr-dvwa` → `80/tcp open http`, and `cr-juice` → `3000/tcp open ppp`. Stop on that **`ppp`** — nmap is *guessing* from the port number, and **it's wrong**. That wrong guess is the whole reason for step A2.

### A2. The habit: `-sV` turns a guess into a fact (~7 min)
```bash
nmap -sV -p 3000 cr-juice
```
> ✅ **You should see** `3000/tcp open http` now — often `Node.js Express framework` — **not** `ppp`. Compare the two:

| Without `-sV` | With `-sV` |
| --- | --- |
| `3000/tcp open ppp` (guessed from the port table) | `3000/tcp open http Node.js Express framework` (probed and confirmed) |
| HTTP scripts' `portrule` says "not http" → **skip** | portrule says "http" → **scripts run** |

**This is why your S6 scripts returned nothing for cr-juice.** Rule for the rest of this session: on any non-standard port, **`-sV` first** — enumeration of a service nmap hasn't identified is enumeration of nothing.

---

## Part B — enumerate the HTTP services (layer the tools) (~20 min)
No single tool tells you everything; each adds a different fact. Run them against **both** targets and watch the profile fill in.

### B1. `whatweb` — the tech-stack fingerprint (~6 min)
`whatweb` reads the page + headers and names the technologies (server, language, framework, libraries):
```bash
whatweb http://cr-dvwa/
whatweb http://cr-juice:3000/
```
> ✅ **You should see** two very different stacks — read *your* output, but typically:

| Target | whatweb typically reports | What it tells you |
| --- | --- | --- |
| `cr-dvwa` | `Apache[2.4.25]`, `PHP`, `HTTPServer[Debian]`, maybe `JQuery` | a classic **Apache + PHP** app (version leaked) |
| `cr-juice` | `HTML5`, `JavaScript`, maybe `Express`/`Angular`, often **no server version** | a modern **Node/JS single-page app** that advertises less |

The *shape* of the stack is a fingerprint: Apache/PHP vs Node/JS tells you which vulnerability classes to expect before you probe further.

### B2. Targeted NSE — now that versions are known (~7 min)
With `-sV` establishing the service, the HTTP scripts fire on both:
```bash
nmap -sV -p 80   --script http-title,http-headers,http-methods,http-enum cr-dvwa
nmap -sV -p 3000 --script http-title,http-headers,http-methods,http-enum cr-juice
```
> ✅ **You should see** per target: the page title, the full response headers, the allowed methods, and any paths `http-enum` recognises. **Note the contrast:** DVWA exposes classic folders (`/config/`, `/docs/`); Juice Shop, being a JS app served dynamically, reveals far fewer filesystem-style paths — a real difference in attack surface, not a tool error.

### B3. `curl` — read the raw truth yourself (~7 min)
Tools summarise; `curl` shows you the actual bytes, so you can confirm what a script reported:
```bash
curl -I http://cr-dvwa/            # headers only (HEAD)
curl -I http://cr-juice:3000/
curl -s http://cr-dvwa/robots.txt  # what the site itself says to avoid
```
> ✅ **You should see** the raw `Server:`, `X-Powered-By:`, `Set-Cookie:` lines for DVWA, and a noticeably **leaner** header set for Juice Shop (often no `Server:` — Express doesn't advertise one by default). `robots.txt`, if present, *hands you* paths the owner wanted hidden — ironically a recon gift.

---

## Part C — turn findings into a profile + the defender's view (~13 min)

### C1. Assemble the service profile (~7 min)
Enumeration's output is a **profile**, not scattered scrolls of text. For each target, write these fields into `notes.md`:
```
Target:        cr-dvwa
Open ports:    80/tcp
Service:       Apache httpd 2.4.25 (Debian)
App stack:     PHP (X-Powered-By present), jQuery
Methods:       GET, POST, OPTIONS, HEAD  (fill from http-methods)
Interesting:   /config/, /docs/, /robots.txt, PHPSESSID (no HttpOnly)
Headers:       no CSP / X-Frame-Options / HSTS  (from S6)
Scan evidence: loot/cr-dvwa-s7.*  (see C2)
```
> ✅ **You should see / note:** one tidy block per target. This is what a real recon report looks like — and exactly the structured record S10 will teach you to generate automatically.

### C2. Save machine-readable evidence (~3 min)
```bash
mkdir -p /work/loot
nmap -sV -p- -oA /work/loot/cr-dvwa-s7 cr-dvwa
```
> ✅ **You should see** `.nmap/.gnmap/.xml` in `/work/loot/` — the greppable/parseable evidence behind your profile (git-ignored; it stays local).

### C3. The defender's view — enumeration is loud (~3 min)
A full enumeration is a **`-p-` sweep (65535 connection attempts) + version probes + a burst of HTTP requests** from one source. That is one of the noisiest things you can do to a target — trivially visible as a port-scan + request flood in any IDS or access log.
> ✅ **You should see / note:** write one line in `notes.md` — "full enumeration = 65k port touches + version probes + HTTP burst from one IP; defenders catch it on connection-rate and the odd-paths/user-agent signals from S6. Thorough recon and loud recon are the same thing — pick your timing (`-T`) accordingly."

---

## What "done" looks like
You can take a target from a bare IP to a **written service profile** — all ports found, every service version-confirmed (never fooled by a `ppp` guess again), the HTTP stack fingerprinted from three angles, and evidence saved for later. You also feel *why* enumeration is the loud, decisive phase of recon. Next session widens this to content discovery (`ffuf`/`gobuster`) — finding the paths `http-enum` didn't.
