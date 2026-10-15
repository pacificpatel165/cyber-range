# Session 6 · Nmap Scripting Engine — Questions

Answer from memory first, then open each level to check. If you can teach the answer, you own it.

## Basic

<details><summary>1. What is `-sC` equivalent to, and what kind of scripts does it run?</summary>

`-sC` ≡ `--script=default`. It runs the **`default`** category — a curated set of scripts that are almost all `safe` (read-only, won't crash or change the target). It's the "just show me the obvious extra info" button.
</details>

<details><summary>2. Why does an NSE HTTP script complete the TCP handshake when `-sS` deliberately doesn't?</summary>

Because the script has to **speak HTTP** — send a real `GET` and read the reply. You can't hold an HTTP conversation over a half-open socket, so NSE does a full `connect()` (like `-sT`). `-sS` only needs the `SYN,ACK` to judge *open/closed*, so it aborts; NSE needs the actual application response.
</details>

<details><summary>3. Where do NSE scripts live on the attacker box, and how do you read what one does without running it?</summary>

They're `*.nse` files in `/usr/share/nmap/scripts/`. Read one before running it with `nmap --script-help <name>` — it prints the description **and the categories**, which tell you how aggressive it is.
</details>

## Mid

<details><summary>4. You run `nmap -p 80 --script "http-* and safe" cr-dvwa`. Explain exactly what that selects and why the quotes matter.</summary>

It selects every script whose name starts with `http-` **and** that is tagged in the `safe` category — the intersection. The quotes matter because `and` and `*` are part of the **NSE selection expression**, not the shell; without quotes the shell would try to glob `http-*` against your current directory and mangle the expression.
</details>

<details><summary>5. From the defender's side, name three signals that give an NSE run away.</summary>

1. The default **user-agent** `Mozilla/5.0 (compatible; Nmap Scripting Engine; https://nmap.org/book/nse.html)` in the access log.
2. **Request rate / fan-out** — many requests from one source in seconds.
3. **Odd paths** — a spray of `GET`s to scanner-known paths (e.g. `/config/`, `/.git/`) a real user never visits, often producing a cluster of 404s.
</details>

<details><summary>6. `http-enum`'s categories are `discovery, intrusive`. Why is running it on `cr-dvwa` fine, but the same script against a client's production site is not — even though it only reads?</summary>

Because category is about **behaviour and authorisation, not just read/write**. `intrusive` means it sends a large, abnormal volume of requests that can disturb or alarm a target (load, log noise, IDS alerts). On `cr-dvwa` you own the target and authorised yourself (your ROE). On a third party's production site, the same traffic is unauthorised active scanning — the legality comes from the **scope**, not from the fact that it "only reads."
</details>

## Advanced

<details><summary>7. An NSE script only runs against a port if the port "matches." What decides the match, and at what point in the scan does the script fire?</summary>

Each script declares a **`portrule`** (or `hostrule`) — a small function that returns true/false for a given port/host (e.g. "run me on any open `http` service, or on ports 80/443/8080…"). After nmap finishes host discovery and port/service detection, it enters the **script scan phase**: for each open port it evaluates every selected script's rule and runs only the ones whose rule returns true. (`version`-category scripts hook into `-sV`; `prerule`/`postrule` scripts run once before/after the whole scan rather than per-port.)
</details>

<details><summary>8. You need to run `http-enum` but not reveal "Nmap" in the logs. How, and why is doing so itself a detectable choice?</summary>

Override the user-agent: `nmap -p 80 --script http-enum --script-args http.useragent='Mozilla/5.0 (Windows NT 10.0; Win64; x64)' cr-dvwa`, and slow down with `-T2`/`--scan-delay`. It's still detectable because the **behaviour** is unchanged — the same burst of requests to the same scanner-known paths from one source. Worse, an *inconsistent* fingerprint (a "browser" user-agent requesting `/.git/`, `/config/`, `/server-status` in order, with no JS/CSS/image requests) is *more* anomalous than an honest Nmap UA. Hiding the name doesn't hide the shape.
</details>

<details><summary>9. Tie it to automation (looking ahead to S10): why is NSE output better raw material for a recon pipeline than copy-pasting the human summary?</summary>

NSE can emit **structured output** (`-oX` XML, or scripts' own key/value fields) that a parser can consume directly — per-host, per-port, per-script results with named fields. A pipeline can then dedupe, prioritise (e.g. "flag every host missing `Content-Security-Policy`"), and feed a report or an anomaly model, instead of re-running scans or scraping text. You're collecting labelled, machine-readable facts — the same shape a detection model would train on.
</details>

> Score yourself: Basic = you can drive NSE. Mid = you understand its noise and safety. Advanced = you understand its internals and how it feeds automation/detection.
