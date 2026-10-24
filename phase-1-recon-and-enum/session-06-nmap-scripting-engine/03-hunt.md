# Session 6 · Nmap Scripting Engine — Hunt (your turn)

Same tooling, new target, less hand-holding. Work it out, then check against the hints.

## The task
From `cr-attacker`, use NSE to turn `cr-juice` from "a port is open" into a **described service** — and notice how a modern Node app answers differently from DVWA's Apache.

> **Reminder (S5 + S7):** Juice Shop's web app listens on **`3000`**, not `80` — use **`-p 3000`** throughout. **And on `3000` you must add `-sV`:** without it, nmap guesses the port is `ppp` (from its port table), so the `http-*` scripts' `portrule` says "not HTTP" and they **silently skip** (empty output). `-sV` probes the port, relabels it `http`, and *then* the scripts fire. On `80` this isn't needed (80 is `http` by default).

## Success criteria
- [ ] Run the **default** scripts (`-sC`) against `cr-juice:3000`. What does `http-title` say, and how does `http-server-header` differ from DVWA's Apache banner?
- [ ] Run `http-headers` and `http-methods` on `3000`. Which allowed methods and which interesting/custom headers come back?
- [ ] Run `http-security-headers` on both `cr-dvwa:80` and `cr-juice:3000`. Which target is missing more, and what would you fix first?
- [ ] Before running `http-enum` against `3000`, check its **category** with `--script-help`. Is it `safe`? Run it and compare the paths it finds to DVWA's.

## Hints

<details><summary>Hint 1 — point NSE at the right port</summary>

```bash
nmap -sV -sC -p 3000 cr-juice                               # version + default scripts on the app port
nmap -sV -p 3000 --script http-headers,http-methods,http-title cr-juice   # -sV REQUIRED on 3000, or scripts skip
```
If you forget `-p 3000` and let it default, the top-1000 still includes 3000 — but naming the port keeps the scripts focused and fast.

</details>

<details><summary>Hint 2 — compare the two servers</summary>

```bash
nmap -p 80       --script http-server-header,http-security-headers cr-dvwa    # 80 = 'http' by default → scripts run
nmap -sV -p 3000 --script http-server-header,http-security-headers cr-juice   # 3000 needs -sV or the scripts SKIP
```
**Why `-sV` on 3000 but not 80:** nmap names a port from its table (`80→http`, `3000→ppp`); `http-*` scripts only run on a port known as HTTP, so on `3000` they skip until `-sV` probes and relabels it. (That's the S7 headline — a port is only "HTTP" once `-sV` proves it.) Apache advertises a version string by default; a Node/Express app often returns a leaner, sometimes custom header set — the *shape* of the headers fingerprints the stack.

</details>

<details><summary>Answer check</summary>

> ⚠️ **Reality check (see S7):** on some Juice Shop builds, `-sV` probes port 3000 but nmap **can't match a signature**, so it shows `3000/tcp open ppp?` and the `http-*` NSE scripts **still skip** (their `portrule` never sees an `http` label). If that happens to you, the NSE answers below won't appear — **use `whatweb http://cr-juice:3000/` and `curl -I http://cr-juice:3000/` instead**; they speak HTTP directly and give you the same facts. nmap failing to name a service is itself a finding, not a mistake on your part.

- **`-sC` on 3000 (when nmap IDs it):** `http-title` returns the Juice Shop app title (the SPA's `<title>`); `http-server-header` is **not** Apache — it reflects the Node stack (often no version, or a framework header), which is already a hardening difference from DVWA.
- **Methods/headers:** `http-methods` typically shows `GET, POST` (a REST/SPA app), and `http-headers` may surface custom `X-` headers specific to Juice Shop (these vary by version — read what *you* get rather than trusting a fixed list).
- **`http-security-headers`:** both are deliberately weak (they're vulnerable apps), but note *which* headers each sets vs omits — that comparison is exactly the triage a real assessment produces.
- **`http-enum` category:** `--script-help http-enum` shows `discovery, intrusive` — not `safe`. It's fine here because `cr-juice` is yours; the paths it finds on a SPA differ from DVWA's classic folders because the app is served by JavaScript, not a directory tree.

</details>

> **The lesson:** the *same* scripts describe two very different stacks, and the differences (banner verbosity, header set, discoverable paths) are the fingerprint you'd record in a recon report. You're no longer scanning ports — you're profiling services.
