# Session 7 · Service enumeration drill — Questions

Answer from memory first, then open each level. Teaching it back = owning it.

## Basic

<details><summary>1. In one sentence each, what's the difference between scanning and enumeration?</summary>

**Scanning** answers *"what's there?"* — the list of open ports. **Enumeration** answers *"what exactly is it and what does it expose?"* — versions, methods, paths, tech stack, banners. Scanning points you at targets; enumeration produces the findings.
</details>

<details><summary>2. Why does enumeration start with `-p-` instead of the default scan?</summary>

The default scan only checks the **top 1000** ports, so a service on a high/odd port (like Juice Shop on 3000) is missed. `-p-` scans all **65535**, so your inventory is complete — you can't enumerate a service you never found.
</details>

<details><summary>3. Your `nmap -p 3000 --script http-title cr-juice` printed nothing. Give the one-word cause and the one-flag fix.</summary>

Cause: **portrule** (the script's `shortport.http` rule said "not HTTP" because nmap guessed port 3000 was `ppp`). Fix: **`-sV`** — it probes the port, confirms it's really HTTP, and then the HTTP scripts' rule matches and they run.
</details>

## Mid

<details><summary>4. Why do `whatweb`, NSE, and `curl -I` all belong in one enumeration — isn't one enough?</summary>

Each reads the same service but surfaces a different fact. `whatweb` names the **tech stack** (server, language, framework, libraries) from combined signals; NSE runs **targeted checks** (methods, enum, security headers) and can emit structured output; `curl -I` shows the **raw, unsummarised headers** so you can verify what the tools claimed. Layering them cross-checks and fills gaps a single tool leaves — and `curl` keeps the tools honest.
</details>

<details><summary>5. Juice Shop sends no `Server:` header and DVWA sends `Server: Apache/2.4.25 (Debian)`. What do you conclude from each, and which is better hardened?</summary>

DVWA's verbose banner leaks exact software + distro → an attacker maps it straight to CVEs. Juice Shop's **absent** `Server:` reflects a modern framework (Express) that doesn't advertise by default → less free intel. On *this specific point*, Juice Shop is better hardened (though it's deliberately vulnerable elsewhere). The lesson: **verbosity of the banner is itself a fingerprint and a hardening signal.**
</details>

<details><summary>6. How can `robots.txt` help an attacker, when its purpose is to tell crawlers what to avoid?</summary>

`robots.txt` lists paths the owner **doesn't want indexed** — which often means **sensitive or interesting** paths (admin panels, backups, APIs). A "Disallow: /admin" is a signpost, not a lock: it stops polite crawlers, not an attacker. So it frequently *hands* an enumerator the very directories worth probing.
</details>

## Advanced

<details><summary>7. `-sV` makes scans slower and louder. When would you deliberately NOT run it, and how else could you identify a service?</summary>

Skip or defer `-sV` when **stealth/speed** matters (a fast port-sweep across many hosts first, version-probing only the interesting ones later), or when you already know the service. Alternatives to identify a service without full `-sV`: read the **banner** yourself (`curl -I`, `nc host port`), infer from the **default port**, use a **single targeted probe** (one HTTP GET), or `-sV --version-intensity 0` for a lighter touch. The trade-off is always confidence vs. noise/time.
</details>

<details><summary>8. You're told to enumerate a client's production web server with minimal disruption. Which parts of today's drill do you change, and how?</summary>

Keep the goal (a full profile) but cut the blast radius: drop `-p-` to a **targeted port range** or slow it (`-T2`, `--max-rate`), run `-sV` only on the ports you'll actually assess, prefer **passive/low-volume** tools (`curl -I`, a single `whatweb`) over `http-enum`'s request burst, scan in a **maintenance window**, and keep the client's written authorisation (your ROE) to hand. The discipline is "smallest action that answers the question" — the same rule as S6's categories.
</details>

<details><summary>9. Tie it to automation (S10): what fields from today's profile would a recon script emit, and why structured over free text?</summary>

Per host: `ip`, `port`, `service`, `version`, `stack[]`, `methods[]`, `interesting_paths[]`, `header_findings[]`, `evidence_file`. Structured (JSON/CSV/`-oX`) beats free text because a pipeline can **dedupe, filter, prioritise, and diff** it ("flag every host with a version-leaking `Server:`", "diff this week's open ports vs last"), and feed reports or an anomaly model — none of which you can do reliably by scraping prose. You're collecting machine-readable facts, not notes.
</details>

> Score yourself: Basic = you can run the funnel. Mid = you understand why you layer tools and read stacks. Advanced = you can tune enumeration for stealth and feed it into automation.
