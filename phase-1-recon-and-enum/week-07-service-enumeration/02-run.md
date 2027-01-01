# Week 7 · Service enumeration drill — Run (the mission)

> **Scope:** your own `cr-dvwa` / `cr-juice`, from inside `cr-attacker`. Start the range + enter the box first:
> ```bash
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-up.sh
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/attack.sh      # now you're root@attacker
> ```
> Every step runs **inside the attacker box**, where targets resolve by name.

> **🔄 Start clean (only if the lab behaves oddly).** In the **Ubuntu** window, in the repo folder:
> ```bash
> bash labs/lab-reset.sh          # shows what it would remove
> bash labs/lab-reset.sh --yes    # removes it
> bash labs/range-up.sh
> ```
> Then open DVWA in your browser and choose **Create / Reset Database**. Your files and saved scans stay.

---

## Contents

- [Part A — find everything, then identify it (~12 min)](#part-a--find-everything-then-identify-it-12-min)
  - [A1. Sweep *all* ports, not just the top 1000 (~5 min)](#a1-sweep-all-ports-not-just-the-top-1000-5-min)
  - [A2. The habit: always `-sV` first — and read the `?` (~7 min)](#a2-the-habit-always--sv-first--and-read-the--7-min)
- [Part B — enumerate the HTTP services (layer the tools) (~20 min)](#part-b--enumerate-the-http-services-layer-the-tools-20-min)
  - [B1. `whatweb` — the tech-stack fingerprint (~6 min)](#b1-whatweb--the-tech-stack-fingerprint-6-min)
  - [B2. Targeted NSE — fires only where nmap IDs the service (~7 min)](#b2-targeted-nse--fires-only-where-nmap-ids-the-service-7-min)
  - [B3. `curl` — read the raw truth yourself (~7 min)](#b3-curl--read-the-raw-truth-yourself-7-min)
- [Part C — turn findings into a profile + the defender's view (~13 min)](#part-c--turn-findings-into-a-profile--the-defenders-view-13-min)
  - [C1. Assemble the service profile (~7 min)](#c1-assemble-the-service-profile-7-min)
  - [C2. Save machine-readable evidence (~3 min)](#c2-save-machine-readable-evidence-3-min)
  - [C3. The defender's view — enumeration is loud (~3 min)](#c3-the-defenders-view--enumeration-is-loud-3-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 25 seconds), then type it yourself**

![Terminal replay. Week 7: when nmap cannot name it](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A — find everything, then identify it (~12 min)

### A1. Sweep *all* ports, not just the top 1000 (~5 min)
The default scan checks 1000 ports; a service hiding on a high port (like Juice Shop's 3000) would be missed. Enumeration starts with **all 65535**:
```bash
nmap -p- cr-dvwa
nmap -p- cr-juice
```
> ✅ **You should see** `cr-dvwa` → `80/tcp open http`, and `cr-juice` → `3000/tcp open ppp`. Stop on that **`ppp`** — nmap is *guessing* from the port number, and **it's wrong**. That wrong guess is the whole reason for step A2.

### A2. The habit: always `-sV` first — and read the `?` (~7 min)
```bash
nmap -sV -p 3000 cr-juice
```
> ✅ **What actually happens — read this carefully.** `-sV` *probes* the port: it connects, gets the full response, and even prints it (you'll see `HTTP/1.1 200 OK … OWASP Juice Shop …` and *"1 service unrecognized despite returning data"*). But nmap matches that reply against its **signature database**, and a modern app like this Juice Shop build **matches nothing** — so nmap keeps the port-table name with a question mark: **`3000/tcp open ppp?`**, not a clean `http`. Learn the three states:

| What you see | What it means |
| --- | --- |
| `3000/tcp open ppp` (no `?`) | **pure guess** from the port table — nmap never probed (the no-`-sV` case) |
| `3000/tcp open ppp?` (with `?`) | nmap **probed and got data**, but couldn't match a signature → unconfirmed |
| `80/tcp open http` (cr-dvwa) | probed **and** matched → a confirmed fact |

**The catch that bites in B2:** because nmap never labelled 3000 as `http`, the NSE `http-*` scripts (whose `portrule` needs that `http` label) **still won't fire — even with `-sV`.** So the rule is: **always run `-sV`**, but when nmap *can't* identify a service, **stop relying on its service-specific scripts and switch to tools that speak the protocol directly** — `whatweb`, `curl`, `nikto` (B1/B3). They don't care what nmap called the port; they just make an HTTP request and read the answer. (`-sV` isn't useless here — the fingerprint it dumped *is* the raw HTTP response, proving the service is plainly OWASP Juice Shop. nmap just couldn't put a name to it.)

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

### B2. Targeted NSE — fires only where nmap IDs the service (~7 min)
```bash
nmap -sV -p 80   --script http-title,http-headers,http-methods,http-enum cr-dvwa
nmap -sV -p 3000 --script http-title,http-headers,http-methods,http-enum cr-juice
```
> ✅ **You should see a split result — and that split *is* the lesson:**

| Target | What fires | Why |
| --- | --- | --- |
| `cr-dvwa` (80 = `http`) | **all four scripts run** — title, headers, methods (`GET HEAD POST OPTIONS`), `http-enum` paths (`/config/`, `/docs/`, `/robots.txt`…) | nmap confirmed `http`, so each `portrule` matched |
| `cr-juice` (3000 = `ppp?`) | **nothing but the `-sV` fingerprint** — no `http-title`/`http-methods` output at all | nmap couldn't label it `http`, so the `http-*` portrules returned false and skipped |

So on cr-juice the NSE path is a **dead end** — which is exactly *why you layer tools*: `whatweb` (B1) and `curl` (B3) already profiled Juice Shop completely without needing nmap's label. **When nmap can't see a service, another tool can.** (For the record, Juice Shop *is* enumerable with NSE on versions nmap recognises — this 2026 build just isn't in its signature DB.)

### B3. `curl` — read the raw truth yourself (~7 min)
Tools summarise; `curl` shows you the actual bytes, so you can confirm what a script reported:
```bash
curl -I http://cr-dvwa/            # headers only (HEAD)
curl -I http://cr-juice:3000/
curl -s http://cr-dvwa/robots.txt  # what the site itself says to avoid
```
> ✅ **You should see** DVWA's raw `Server: Apache/2.4.25` and `Set-Cookie:` lines, versus Juice Shop with **no `Server:`** (Express doesn't advertise) but headers of its own — note **`Access-Control-Allow-Origin: *`** (wide-open CORS — a real finding), plus `X-Content-Type-Options`, `X-Frame-Options: SAMEORIGIN`, and the joke `X-Recruiting: /#/jobs`. `robots.txt` can *hand you* hidden paths — though DVWA's just says `Disallow: /` (block everything), which leaks nothing specific. This is the ground truth that confirms what `whatweb` summarised — and, for cr-juice, everything nmap's NSE couldn't.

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
Headers:       no CSP / X-Frame-Options / HSTS  (from W6)
Scan evidence: loot/cr-dvwa-s7.*  (see C2)
```
> ✅ **You should see / note:** one tidy block per target. This is what a real recon report looks like — and exactly the structured record W10 will teach you to generate automatically.

### C2. Save machine-readable evidence (~3 min)
```bash
mkdir -p /work/loot
nmap -sV -p- -oA /work/loot/cr-dvwa-s7 cr-dvwa
```
> ✅ **You should see** `.nmap/.gnmap/.xml` in `/work/loot/` — the greppable/parseable evidence behind your profile (git-ignored; it stays local).

### C3. The defender's view — enumeration is loud (~3 min)
A full enumeration is a **`-p-` sweep (65535 connection attempts) + version probes + a burst of HTTP requests** from one source. That is one of the noisiest things you can do to a target — trivially visible as a port-scan + request flood in any IDS or access log.
> ✅ **You should see / note:** write one line in `notes.md` — "full enumeration = 65k port touches + version probes + HTTP burst from one IP; defenders catch it on connection-rate and the odd-paths/user-agent signals from W6. Thorough recon and loud recon are the same thing — pick your timing (`-T`) accordingly."

---

## What "done" looks like
You can take a target from a bare IP to a **written service profile** — all ports found, every service version-confirmed (never fooled by a `ppp` guess again), the HTTP stack fingerprinted from three angles, and evidence saved for later. You also feel *why* enumeration is the loud, decisive phase of recon. Next week widens this to content discovery (`ffuf`/`gobuster`) — finding the paths `http-enum` didn't.
