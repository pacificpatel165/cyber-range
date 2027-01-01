# Week 6 · Nmap Scripting Engine (NSE) — Run (the mission)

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
  - [C2. How loud is it? — the defender's view (~6 min)](#c2-how-loud-is-it--the-defenders-view-6-min)
  - [C3. Detect & fix — the defender's two jobs (~6 min)](#c3-detect--fix--the-defenders-two-jobs-6-min)
- [Part D — the aggressive categories, on your own target (~15 min, optional)](#part-d--the-aggressive-categories-on-your-own-target-15-min-optional)
  - [D1. `vuln` — the one aggressive tier you can just run on your lab (~6 min)](#d1-vuln--the-one-aggressive-tier-you-can-just-run-on-your-lab-6-min)
  - [D2. `brute` — read it, understand it, **defer** it (~4 min)](#d2-brute--read-it-understand-it-defer-it-4-min)
  - [D3. `dos` and `exploit` — the "read-only in this range" tier (~5 min)](#d3-dos-and-exploit--the-read-only-in-this-range-tier-5-min)
  - [D4. The blast-radius ladder (the takeaway)](#d4-the-blast-radius-ladder-the-takeaway)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 25 seconds), then type it yourself**

![Terminal replay. Week 6: one script, two viewpoints](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A — the quick win: default scripts (~10 min)

### A1. `-sC`: run the default script set (~5 min)
`-sC` is shorthand for `--script=default` — the curated "safe to run" scripts. Point it at the one open port you already found in W5.
```bash
nmap -sC -p 80 cr-dvwa
nmap -sV -sC -p 80 cr-dvwa     # add version detection in the same run
```
> ✅ **You should see** extra lines *under* the port that a plain scan never showed — things like `http-title:`, `http-server-header: Apache/2.4.25 (Debian)`, and maybe `http-methods:`. Each `| script-name:` line is one script's answer. The port result (`80/tcp open http`) is the same as W5 — **everything indented under it is new, and it came from a script, not the scan.**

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
This is the W5 tie-in. A bare `-sS` never completed a handshake; an NSE http script **must**, because it speaks HTTP. Prove it with two shells.

| | Shell 1 (capture) | Shell 2 (the script) |
| --- | --- | --- |
| command | `tshark -i eth0 -f "host cr-dvwa and tcp port 80" -c 30 2>/dev/null` | `nmap -p 80 --script http-title cr-dvwa` |

> ✅ **You should see (shell 1)** — and compare it directly to the W5 B1 capture:

| W5 `-sS` (half-open) | W6 NSE http script |
| --- | --- |
| `SYN` → `SYN,ACK` → **`RST`** (you abort) | `SYN` → `SYN,ACK` → **`ACK`** (handshake **completes**) |
| never talks to the app | then `GET / HTTP/1.1` + `User-Agent: … Nmap Scripting Engine …`, and the server's `HTTP/1.1 …` reply |

The script **completed the connection and spoke HTTP** — that's why it can read a title, and also why it's **loud**: the request reached the application and carries a self-identifying user-agent. (To read the HTTP text itself, use the verbose capture from W5's deep-dive: add `-V`, or filter `-Y http`.)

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

### C2. How loud is it? — the defender's view (~6 min)
You attacked from `cr-attacker` and read nmap's tidy summary. Now sit in the **target's** chair: every script request reached DVWA and landed in its access log. See it from both sides.

**Attacker side — fire one request (silenced on *your* screen only):**
```bash
# from cr-attacker. The redirections just hush nmap's own output — see the note below.
nmap -p 80 --script http-title cr-dvwa 2>/dev/null >/dev/null
```

**Defender side — read what the target recorded.** Run this on the **WSL host** (where Docker runs), *not* inside `cr-attacker`:
```bash
docker exec cr-dvwa tail -n 20 /var/log/apache2/access.log
# (alternative, if that file is empty on your build:)   docker logs --tail 20 cr-dvwa
```
> ✅ **You should see** your scan's `GET /` lines from the attacker's IP, and — in Apache's default "combined" log format — the give-away user-agent `Mozilla/5.0 (compatible; Nmap Scripting Engine; https://nmap.org/book/nse.html)`. **That string is the fingerprint.** (If your log format omits the user-agent, it's still in the raw request — the exact header you captured on the wire in B4.)

> ⚠️ **The redirections do _not_ make you stealthy — a common beginner trap.** `>/dev/null` discards nmap's **stdout** (fd 1); `2>/dev/null` discards its **stderr** (fd 2); together they silence *your own terminal on the attacker box*. The target still received and logged every request — hiding your screen is not hiding from the target. (`2>/dev/null` **alone** would hush only errors and still print results.) Real evasion changes **behaviour**, not your screen: `--script-args http.useragent='Mozilla/5.0 …'` (drop the Nmap name), `-T2` (slower), fewer scripts — and even that only *shrinks* the fingerprint, it never un-sends the requests.

> ✅ **Note for `notes.md`:** "NSE = completed connections + a self-identifying `Nmap Scripting Engine` user-agent + a burst of odd paths from one IP, all in the target's access log. Silencing nmap's own output (`2>/dev/null >/dev/null`) changes nothing the target sees — real evasion = change behaviour (UA, timing), not redirect your screen."

### C3. Detect & fix — the defender's two jobs (~6 min)
Important framing: **Detect and Fix are *defender-side* — neither is an nmap command.** nmap is what *you* (attacker) use to **read the posture** and later to **verify** the defender's work. Three chairs, in order:

**1. Read the posture (attacker chair — this is recon, not a fix):**
```bash
nmap -p 80 --script http-security-headers cr-dvwa
```
> How to read your output: the script sent **one normal request**, got **all** the response headers back, and **reports only the security-relevant ones** — it strips nothing on the wire, it just focuses its *report*. **Listed = present; not listed = missing.** Your run showed only caching headers (`Cache-Control`, `Pragma`, `Expires` — the 2009 date is a "never cache this page" trick), and **none** of the protective ones — so the fix list is everything absent: `Content-Security-Policy` (anti-XSS), `X-Frame-Options` (anti-clickjacking), `Strict-Transport-Security` (force HTTPS), `X-Content-Type-Options` (anti-MIME-sniff), `Referrer-Policy`.

**2. Detect (defender chair — catch the scan):** the C2 fingerprints become rules. On the lab you can literally catch your own scan — run on the **WSL host**:
```bash
docker exec cr-dvwa grep -i "Nmap Scripting Engine" /var/log/apache2/access.log
```
> ✅ **You should see** your scan's log lines matched by the user-agent — that one `grep` *is* a detection rule in miniature. In production this lives in a **WAF** (Web Application Firewall — a request filter in front of the app, e.g. ModSecurity/Cloudflare): *"if User-Agent contains 'Nmap' → block + alert,"* plus rate rules (too many requests/sec from one IP) and 404-spray rules.

**3. Fix (defender chair — _concept only_ in this repo; you'll DO it later):** applying the fix is **defence work**, so here we only *name each fix and explain why it works* — the hands-on hardening is a separate lab (see the 🎓 note). These are **web-server/PHP settings**, *not* DVWA's GUI (its Security page only sets the training modules' difficulty — it can't touch HTTP headers). A defender hardens at the layer that *emits* each thing:

| What the scan saw | The fix | Why it works | Layer that emits it |
| --- | --- | --- | --- |
| `Server: Apache/2.4.25 (Debian)` | `ServerTokens Prod` | Apache reports just "Apache" — no version/OS to fingerprint | Apache |
| `X-Powered-By: PHP/…` | `expose_php = Off` | PHP stops advertising its version | PHP |
| no `Content-Security-Policy` | `Header set Content-Security-Policy "default-src 'self'"` | browser runs scripts only from your own origin → blunts XSS | Apache `mod_headers` |
| no `X-Frame-Options` | `Header set X-Frame-Options "DENY"` | page can't be put in an `<iframe>` → blocks clickjacking | Apache `mod_headers` |
| no `X-Content-Type-Options` | `Header set X-Content-Type-Options "nosniff"` | browser won't guess content types → blocks MIME-sniffing tricks | Apache `mod_headers` |

Why we *don't* run it here: actually applying these means editing Apache/PHP config files **inside** the container, enabling `mod_headers`, reloading Apache, and making it survive `range-down` — enough moving parts (EOL image, module off by default, reload-vs-restart) that it deserves a focused lab, not a side-quest in a recon week.

> 🎓 **Where you'll actually DO this (real practice, later):** hardening is **defence**, so it belongs in **cyber-forge** (your defence repo) as a proper before/after lab — edit the config, reload, re-scan, and persist it via a `Dockerfile`. When you reach that week, ping me and we'll build it as a fully runnable week (same targets, maybe the same nmap checks, plus `curl -I` to read headers directly). In **Cyber-Range**, the runnable half is reading the posture — that's below.

**Verify / read the posture (attacker chair — this part you _can_ run now):**
```bash
nmap -sV -p 80 cr-dvwa                               # the Server: banner — your baseline
nmap -p 80 --script http-security-headers cr-dvwa    # which protective headers are present vs missing
```
> ✅ **You should see** the version-leaking `Server:` banner and the missing-headers list — the **"before" picture**, and that list *is* the defender's to-do list. You'll capture the **"after" picture** in the cyber-forge hardening lab by re-running these exact two commands once the fixes are applied. (Here, reading posture is the attacker's job; applying the fix is cyber-forge's.)

---

## Part D — the aggressive categories, on your own target (~15 min, optional)

Everything so far was `safe`/`discovery`. Now the loud end of the ladder — `vuln`, `intrusive`, `brute`, `exploit`, `dos`. **These are legal here only because `cr-dvwa`/`cr-juice` are yours and isolated** (your Week 1 ROE). The professional habit you're drilling: the *higher* the category, the more you **read before you run**, and some you don't run at all. Each sub-part below is a rung up that ladder.

### D1. `vuln` — the one aggressive tier you can just run on your lab (~6 min)
`vuln` scripts actively check for *known* weaknesses. They're read-oriented (they don't change the target), but they send a large, abnormal burst — which is why they're not in `-sC`. On your own DVWA, run the whole category:
```bash
nmap -sV --script vuln -p 80 cr-dvwa        # slow + very noisy — this is expected
```
> ✅ **You should see** it take noticeably longer than `-sC`, then print a block of `vuln`-script results. Content is build-dependent — read what *you* get — but you'll typically see checks like `http-csrf`, `http-dombased-xss`, `http-stored-xss`, or `http-slowloris-check`, each reporting either a finding or "couldn't confirm." **Key point:** a finding here is a *lead*, not proof — NSE flags a candidate; you confirm it by hand in a later phase. And notice the cost: one command just sent dozens of probes the server logged.

### D2. `brute` — read it, understand it, **defer** it (~4 min)
`brute` scripts guess credentials against a login. The risk isn't reading — it's **account lockouts, log floods, and (on real targets) a clear line crossed**. So the drill here is to *inspect*, not fire:
```bash
nmap --script-help http-form-brute        # read what it needs and does — don't run it yet
```
> ✅ **You should see** it describe a script that needs a **form, a userlist, and a passlist** (from SecLists) and hammers the login. We **don't** run it this week because: (1) DVWA's login needs a session + CSRF token, so a naive run just fails noisily, and (2) brute-forcing deserves its own focused week. You'll do real credential attacks in **Phase 7 (hydra/john)** and against **DVWA's own Brute Force module in Phase 5** — with the right setup, not a blind swing here.

### D3. `dos` and `exploit` — the "read-only in this range" tier (~5 min)
The top of the ladder actually *breaks* or *changes* the target:
```bash
nmap --script-help "dos"                   # list the dos scripts + what each does — reading only
```
> ✅ **You should see** descriptions of scripts designed to **exhaust or crash** a service. **Do not run `dos` against the range** — a crashed `cr-dvwa` ends your session, and on anything you don't own it's an attack, full stop. `exploit` scripts go further and *change state* by firing a specific CVE; almost none match our two apps, and real exploitation is **Phase 6 (Metasploit + Metasploitable)** where the target exists for it. Reading the description *is* the exercise here.

### D4. The blast-radius ladder (the takeaway)
| Category | What running it actually costs | On your own `cr-*` lab? | You'll do it for real in |
| --- | --- | --- | --- |
| `safe` / `default` / `discovery` | log noise only | yes, freely | now (Parts A–C) |
| `vuln` | heavy noise; produces *leads* to verify | yes — ran it in D1 | now + confirm later |
| `brute` | lockouts, log floods | **read-only here** | Phase 7 (hydra) / Phase 5 |
| `exploit` | changes target state (fires a CVE) | **read-only here** | Phase 6 (Metasploit) |
| `dos` | crashes/degrades the service | **never run in the range** | studied, not fired |

> The rule you're internalising: **authorisation (your ROE) says *may I*, category says *how big is the blast* — and you run the smallest thing that answers the question.** That judgment is what separates a tester from someone who just ran `--script vuln` at a client and took their site down.

---

## What "done" looks like
You can turn an open port into a described service: run default and targeted scripts, pick scripts by category safely, read a script before trusting it, and — the key insight — you've **watched an NSE script complete a real connection and speak HTTP on the wire**, so you understand both why it's powerful and why it's loud. You've also climbed the **blast-radius ladder** — run `vuln` on your own target, and learned which categories you *read* rather than fire, and where you'll use each for real. Next week turns these findings into a repeatable enumeration drill.
