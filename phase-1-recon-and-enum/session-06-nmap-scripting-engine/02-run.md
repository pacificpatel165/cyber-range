# Session 6 · Nmap Scripting Engine (NSE) — Run (the mission)

> **Scope:** your own `cr-dvwa` / `cr-juice`, from inside `cr-attacker`. Start the range + enter the box first:
> ```bash
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-up.sh
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/attack.sh      # now you're root@attacker
> ```
> Every step runs **inside the attacker box**, where targets resolve by name.

---

## Contents

- [Part A — the quick win: default scripts (~10 min)](#part-a--the-quick-win-default-scripts-10-min)
  - [A1. `-sC`: run the default script set (~5 min)](#a1--sc-run-the-default-script-set-5-min)
  - [A2. Where do these scripts live? (~5 min)](#a2-where-do-these-scripts-live-5-min)
- [Part B — targeted scripts, categories, and *seeing* the request (~20 min)](#part-b--targeted-scripts-categories-and-seeing-the-request-20-min)
  - [B1. Read a script *before* you run it (~4 min)](#b1-read-a-script-before-you-run-it-4-min)
  - [B2. Run targeted scripts by name (~5 min)](#b2-run-targeted-scripts-by-name-5-min)
  - [B3. Select scripts by **category**, with boolean logic (~4 min)](#b3-select-scripts-by-category-with-boolean-logic-4-min)
  - [B4. See it on the wire — a script makes a *real* request (~7 min)](#b4-see-it-on-the-wire--a-script-makes-a-real-request-7-min)
- [Part C — safety, noise, and the defender's view (~15 min)](#part-c--safety-noise-and-the-defenders-view-15-min)
  - [C1. The one-to-one mapping: finding ↔ request (~5 min)](#c1-the-one-to-one-mapping-finding--request-5-min)
  - [C2. How loud is it? — the defender's view (~5 min)](#c2-how-loud-is-it--the-defenders-view-5-min)
  - [C3. Fix & detect (~5 min)](#c3-fix--detect-5-min)
- [What "done" looks like](#what-done-looks-like)

---

## Part A — the quick win: default scripts (~10 min)

### A1. `-sC`: run the default script set (~5 min)
`-sC` is shorthand for `--script=default` — the curated "safe to run" scripts. Point it at the one open port you already found in S5.
```bash
nmap -sC -p 80 cr-dvwa
nmap -sV -sC -p 80 cr-dvwa     # add version detection in the same run
```
> ✅ **You should see** extra lines *under* the port that a plain scan never showed — things like `http-title:`, `http-server-header: Apache/2.4.25 (Debian)`, and maybe `http-methods:`. Each `| script-name:` line is one script's answer. The port result (`80/tcp open http`) is the same as S5 — **everything indented under it is new, and it came from a script, not the scan.**

### A2. Where do these scripts live? (~5 min)
```bash
ls /usr/share/nmap/scripts/ | head                 # the .nse script files
ls /usr/share/nmap/scripts/ | wc -l                # how many you have
ls /usr/share/nmap/scripts/http-* | head           # just the HTTP ones
```
> ✅ **You should see** hundreds of `*.nse` files. `-sC` ran only the `default`-category subset of these; the rest you call by name or category (Part B). Good to know they're just files on disk you can read.

---

## Part B — targeted scripts, categories, and *seeing* the request (~20 min)

### B1. Read a script *before* you run it (~4 min)
Never run a script you can't describe. `--script-help` prints what it does **without running it**:
```bash
nmap --script-help http-enum
nmap --script-help http-methods
```
> ✅ **You should see** a description and the script's **categories** (e.g. `http-enum` = `discovery`, `intrusive`). That category line is your safety check from the brief — now you know `http-enum` is noisier than a `safe` script before you fire it.

### B2. Run targeted scripts by name (~5 min)
```bash
nmap -p 80 --script http-headers,http-methods,http-title cr-dvwa
nmap -p 80 --script http-enum cr-dvwa
```
> ✅ **You should see** `http-methods` list the allowed HTTP verbs, `http-headers` dump the response headers, and `http-enum` report any interesting paths it recognises (content varies by DVWA build — read what *you* get; e.g. a `/config/` or `/docs/` line is the script finding a known path). **Finding = a fact about the service you didn't have a minute ago.**

### B3. Select scripts by **category**, with boolean logic (~4 min)
You don't have to name scripts one by one — pick a set with an expression:
```bash
nmap -p 80 --script "http-* and safe" cr-dvwa      # every http-* script that is also 'safe'
```
> ✅ **You should see** a batch of `http-` results, but only from scripts tagged `safe` — a controlled way to cast a wide net without running anything `intrusive`. The quotes matter (`and` is an NSE expression, not a shell operator).

### B4. See it on the wire — a script makes a *real* request (~7 min)
This is the S5 tie-in. A bare `-sS` never completed a handshake; an NSE http script **must**, because it speaks HTTP. Prove it with two shells.

| | Shell 1 (capture) | Shell 2 (the script) |
| --- | --- | --- |
| command | `tshark -i eth0 -f "host cr-dvwa and tcp port 80" -c 30 2>/dev/null` | `nmap -p 80 --script http-title cr-dvwa` |

> ✅ **You should see (shell 1)** — and compare it directly to the S5 B1 capture:

| S5 `-sS` (half-open) | S6 NSE http script |
| --- | --- |
| `SYN` → `SYN,ACK` → **`RST`** (you abort) | `SYN` → `SYN,ACK` → **`ACK`** (handshake **completes**) |
| never talks to the app | then `GET / HTTP/1.1` + `User-Agent: … Nmap Scripting Engine …`, and the server's `HTTP/1.1 …` reply |

The script **completed the connection and spoke HTTP** — that's why it can read a title, and also why it's **loud**: the request reached the application and carries a self-identifying user-agent. (To read the HTTP text itself, use the verbose capture from S5's deep-dive: add `-V`, or filter `-Y http`.)

---

## Part C — safety, noise, and the defender's view (~15 min)

### C1. The one-to-one mapping: finding ↔ request (~5 min)
Every NSE finding traces to a request the target saw. Put them side by side:

| NSE reported (attacker view) | …because on the wire it sent (target's view) |
| --- | --- |
| `http-title: …` | a `GET /` and read the `<title>` from the HTML |
| `http-methods: GET, POST, OPTIONS…` | an `OPTIONS *` (or per-path) request, read the `Allow:` header |
| `http-enum: /config/ …` | a burst of `GET /config/`, `/docs/`, … probing known paths |

> ✅ **You should note:** NSE's power *is* its noise — every answer is a logged request. A script that finds 10 paths sent ~10 requests the server recorded.

### C2. How loud is it? — the defender's view (~5 min)
You attacked; now flip to the target. An NSE run looks like **many requests from one source in seconds, several to paths a real user never visits, all carrying the `Nmap Scripting Engine` user-agent.** That is trivially detectable:
```bash
# from the attacker box, show the fingerprint a defender would grep for:
nmap -p 80 --script http-title cr-dvwa 2>/dev/null >/dev/null   # (run it)
```
> ✅ **You should see / note:** write one line in `notes.md` — "NSE = completed connections + a self-identifying `Nmap Scripting Engine` user-agent + a burst of odd paths from one IP; a defender detects it by user-agent, request rate, and 404-to-odd-paths. Attackers evade with `--script-args http.useragent='Mozilla/5.0'` and slower timing — which is itself the tell that someone's hiding."

### C3. Fix & detect (~5 min)
The detect-and-fix half, as always:
- **Detect:** a WAF / access-log rule on the `Nmap Scripting Engine` user-agent, on request-rate per source, or on a spray of 404s to scanner-known paths.
- **Fix (reduce what a script can learn):** DVWA leaks `Server: Apache/2.4.25 (Debian)` and version banners — a hardened server sets `ServerTokens Prod` (drop the version), removes `X-Powered-By`, and adds the security headers `http-security-headers` looks for. You can *see* the before-state now:
```bash
nmap -p 80 --script http-security-headers cr-dvwa
```
> ✅ **You should see** the script flag missing headers (e.g. no `Content-Security-Policy`, no `X-Frame-Options`). That list *is* the fix list — each missing header is a hardening task a defender would close.

---

## What "done" looks like
You can turn an open port into a described service: run default and targeted scripts, pick scripts by category safely, read a script before trusting it, and — the key insight — you've **watched an NSE script complete a real connection and speak HTTP on the wire**, so you understand both why it's powerful and why it's loud. Next session turns these findings into a repeatable enumeration drill.
