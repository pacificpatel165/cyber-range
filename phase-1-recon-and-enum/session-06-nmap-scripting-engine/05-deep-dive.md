# Session 6 · Nmap Scripting Engine — Deep dive (optional · the "how and why" layer)

_For when you want the machinery underneath. This is the "so I can teach it" depth._

## The stack you're actually testing (know your terrain)
Before running any tool, know *what layers* it pokes — otherwise the output is noise. Here the **tool** is NSE; the **terrain** is a web application, which is a stack of distinct concepts sitting on top of each other. NSE simply has a conversation with that stack and reports what each layer said.

```
You (cr-attacker)
   │  run an NSE http script
   ▼
TCP connection to port 80
   │  speaks …
   ▼
HTTP  ── the request/response *language* (GET /, headers come back)   ← the protocol
   │  handled by …
   ▼
Apache httpd 2.4.25  ── the *web-server* program that answers HTTP    ← the server
   │  which runs …
   ▼
PHP (DVWA's code)  ── the *application*: builds the page, sets cookies ← the app
   │  returns …
   ▼
HTML page + HTTP headers + cookies  ── what finally comes back        ← the content
```

**Every line of your scan output came from a *specific* layer** — read them back and place each one:

| Output you saw | Which layer produced it |
| --- | --- |
| `Server: Apache/2.4.25 (Debian)` | the **web server** (Apache naming itself) |
| `X-Powered-By: PHP/…`, `Set-Cookie: PHPSESSID=…`, `security=low` | the **application** (PHP / DVWA) |
| `Content-Type`, `Cache-Control`, `X-Frame-Options`, … | the **HTTP** layer (response headers) |
| the page `<title>`, the `login.php` form | the **HTML / content** layer |

**Where NSE sits:** an `http-*` script is just a **scripted HTTP client** — it does what a browser does (open a full TCP connection, send `GET /`, read the reply) but automated and without drawing the page. That one fact explains three things you saw:
- **Why it completes the handshake** (B4) — you can't talk HTTP over a half-open socket.
- **Why `http-*` scripts only run on web ports** — their `portrule` is `shortport.http`; aim one at a non-HTTP port and it never fires.
- **Why `--script dos -p 80` did nothing** — most `dos` scripts speak **SMB / Avahi / IPv6**, not HTTP, so against port 80 no script's rule matched. "No crash" meant *wrong terrain for those scripts*, **not** "dos is harmless."

**HTTP vs HTTPS — the one protocol difference that changes everything:**
- **HTTP** (DVWA, port 80) is **plaintext** — nmap, `tshark`, and `curl` read the headers and body straight off the wire (that's why B4 let you *see* the request).
- **HTTPS** (port 443) is the *same* HTTP **wrapped in TLS encryption**. On the wire you'd see only ciphertext; you'd use the `ssl-*` scripts to inspect the certificate/ciphers, and the body stays hidden unless you terminate TLS yourself. DVWA is plain HTTP — which is exactly why this whole session could read everything in the clear.

## What NSE actually is
NSE is a **Lua interpreter embedded in nmap**, plus a library of ~600 scripts and a set of helper libraries (`http`, `shortport`, `stdnse`, `nmap`…). Lua was chosen because it's tiny, fast, and easy to embed in C — nmap *is* C, and it runs each script inside that embedded VM, handing it nmap's own networking so scripts get fast, raw-capable I/O for free.

A script is a `.nse` file with three things:
1. **metadata** — `description`, `author`, `license`, and `categories` (the safety/behaviour tags).
2. **a rule** — `portrule` or `hostrule`: a function returning true/false that decides *whether this script applies* to a given port/host.
3. **an action** — the function that runs when the rule matches, does the protocol work, and returns the result nmap prints.

```lua
-- sketch of an http script
categories = {"default", "safe", "discovery"}
portrule = shortport.http          -- "run me on any HTTP-ish open port"
action = function(host, port)
  local r = http.get(host, port, "/")   -- a REAL request
  return extract_title(r.body)
end
```
That `portrule = shortport.http` line is why `-sC` "just knows" to run http scripts on port 80, 3000, 8080… — the rule matches the *service*, not a hard-coded port number.

## The scan phases — when scripts fire
NSE runs in **three phases**, and knowing them explains the ordering you see:
1. **prerule** scripts — run **once, before** any scanning (e.g. pull a target list from a registry). No host needed.
2. **host/port rules** — the main phase. After nmap does host discovery + port scan + (`-sV`) version detection, it visits each open port and runs every **selected** script whose `portrule` returns true. This is where `http-title`, `http-enum`, etc. execute — *after* the port is known open, which is why NSE always comes "under" the port line in the output.
3. **postrule** scripts — run **once, after** everything (e.g. summarise or correlate results across hosts).

So the pipeline is: *discover host → find open ports → (detect versions) → run matching scripts → (postrule summary)*. NSE is bolted onto the end of the scan you already understand from S5.

## `script.db` and how selection resolves
`/usr/share/nmap/scripts/script.db` is a generated index mapping **script → categories**. When you write `--script "http-* and safe"`, nmap resolves the expression against `script.db`: take every entry whose filename matches `http-*` **and** whose category set contains `safe`. If you add or edit scripts, rebuild the index with `nmap --script-updatedb`. `-sC` is simply `--script` resolving the `default` category from that same db.

## Why category ≠ read/write (the part people get wrong)
It's tempting to read `safe` as "read-only" and `intrusive` as "writes." That's not it. The axis is **"could this disturb, alarm, or be unwelcome on the target?"**:
- `http-enum` is `intrusive` yet only *reads* — because it fires a **large, abnormal burst** of requests to guessed paths. Volume and abnormality, not mutation, make it intrusive.
- `brute` guesses credentials (could lock accounts), `dos` can crash a service, `exploit` changes state, `malware` touches known-bad indicators. These carry real consequences.
The practical takeaway: **authorisation and blast-radius** govern what you run, and the category is nmap's hint about blast-radius. Your ROE is the authorisation half.

## The architect angle (your lane)
- **Banner/stack verbosity is a design decision.** DVWA's `Server: Apache/2.4.25 (Debian)` and `X-Powered-By` are free intel for an attacker. The hardening (`ServerTokens Prod`, strip `X-Powered-By`, set CSP/HSTS/X-Frame-Options) is the same "say the minimum on the management plane" discipline you apply to network elements — don't advertise your model and firmware to anyone who connects.
- **Capability query vs reachability.** NSE is the packet-world version of a structured `<get>` against a capability model. The lesson that *interrogation is loud and logged* is exactly why real management planes gate and audit even read operations (NACM read rules, audit logs) — reads are not free of consequence.

## Security response headers, in plain English
A **response header is a one-line instruction from the server to the browser.** Security headers are the server saying *"please switch this protection on."* The **browser is the enforcer**; the header is the request. If a header is **missing**, the browser falls back to its **permissive default** — so an attack it *could* have blocked gets through. "DVWA is missing security headers" just means the server never asked the browser to turn its defences on.

| Header a hardened server sends | Plain meaning | The attack it blocks | Everyday analogy |
| --- | --- | --- | --- |
| `Content-Security-Policy: default-src 'self'` | only run scripts/content from **my own** site | **XSS** — an injected `<script>` from elsewhere is refused | a **bouncer with a guest list** — gatecrashers turned away |
| `X-Frame-Options: DENY` | never show my page **inside a frame** on another site | **clickjacking** — your real page framed invisibly over fake buttons | "don't put my **shop window inside your store**" |
| `X-Content-Type-Options: nosniff` | trust the content type I declared, **don't guess** | **MIME-sniffing** — a file the browser guesses is JavaScript and runs | "**read the label, don't sniff** the tin" |
| `Strict-Transport-Security` (HSTS) | always reach me over **HTTPS**, never plain HTTP | **downgrade / man-in-the-middle** interception | "always use the **locked door**, never the open one" |

**Plus the cookie flags** (your `vuln` scan flagged `PHPSESSID: httponly flag not set`):
- **`HttpOnly`** — JavaScript *can't read* this cookie, so an XSS can't steal your session. (Missing on DVWA.)
- **`Secure`** — the cookie is sent **only** over HTTPS, so it can't leak over plain HTTP.

**Read your own evidence:** `curl -I http://cr-dvwa/` prints the raw headers. DVWA sends `Server:` (version leak), `Set-Cookie` (no `HttpOnly`/`Secure`), and caching headers — and **none** of the four above. Each missing one is a line on the defender's to-do list. It's also why the `http-security-headers` script's "present" list was so short: it can only report headers that are actually there, so **absence = the finding.**

## AI/ML angle
NSE is where recon output becomes **structured enough to automate on**. `-oX` gives per-host/port/script XML; many scripts emit named fields. Feed that into a pipeline and you can:
- **Triage by rule:** "flag every host missing `Content-Security-Policy`" (what `http-security-headers` tells you), or "every service advertising a version string."
- **Detect by behaviour:** the defender's model of *your* scan (requests-per-source-per-minute, unique paths, 404 ratio, user-agent) is a classic anomaly-detection feature set on HTTP logs — the same NetMind-style telemetry you'd model. When you save NSE output and captures now, you're generating the labelled "this is active scanning" data such a model learns from.

## Go further (optional)
- Read a real script end to end: `less /usr/share/nmap/scripts/http-title.nse` — find its `portrule` and `action`. It's short and readable even if you've never written Lua.
- Emit XML and look at the structure you'd parse later: `nmap -p 80 -oX /work/loot/cr-dvwa-nse.xml --script http-headers,http-title cr-dvwa` then `less /work/loot/cr-dvwa-nse.xml`.
- Full reference: [nmap.org/book/nse.html](https://nmap.org/book/nse.html) (the NSE documentation) and the [script library](https://nmap.org/nsedoc/).
