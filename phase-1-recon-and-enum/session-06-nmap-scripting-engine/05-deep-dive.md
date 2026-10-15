# Session 6 · Nmap Scripting Engine — Deep dive (optional · the "how and why" layer)

_For when you want the machinery underneath. This is the "so I can teach it" depth._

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

## AI/ML angle
NSE is where recon output becomes **structured enough to automate on**. `-oX` gives per-host/port/script XML; many scripts emit named fields. Feed that into a pipeline and you can:
- **Triage by rule:** "flag every host missing `Content-Security-Policy`" (what `http-security-headers` tells you), or "every service advertising a version string."
- **Detect by behaviour:** the defender's model of *your* scan (requests-per-source-per-minute, unique paths, 404 ratio, user-agent) is a classic anomaly-detection feature set on HTTP logs — the same NetMind-style telemetry you'd model. When you save NSE output and captures now, you're generating the labelled "this is active scanning" data such a model learns from.

## Go further (optional)
- Read a real script end to end: `less /usr/share/nmap/scripts/http-title.nse` — find its `portrule` and `action`. It's short and readable even if you've never written Lua.
- Emit XML and look at the structure you'd parse later: `nmap -p 80 -oX /work/loot/cr-dvwa-nse.xml --script http-headers,http-title cr-dvwa` then `less /work/loot/cr-dvwa-nse.xml`.
- Full reference: [nmap.org/book/nse.html](https://nmap.org/book/nse.html) (the NSE documentation) and the [script library](https://nmap.org/nsedoc/).
