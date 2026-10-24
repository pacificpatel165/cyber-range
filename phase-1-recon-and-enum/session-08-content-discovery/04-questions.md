# Session 8 · Web content discovery — Questions

Answer from memory first, then open each level.

## Basic

<details><summary>1. What is content discovery, and why doesn't a web crawler replace it?</summary>

Content discovery finds paths a site serves but **doesn't link to** (admin pages, backups, `.git`, API endpoints), by requesting many likely paths from a **wordlist** and watching which respond. A crawler only follows **links**, so it can never reach unlinked content — the exact content most worth finding.
</details>

<details><summary>2. What does a `403 Forbidden` on a discovered path tell you, and why is it not a dead end?</summary>

`403` means **the path exists** but the server refuses to serve it to you. That's a positive finding — you've confirmed something is there (a protected directory, a restricted file). It's a lead to pursue (different method, auth, bypass), not a "nothing here" like a `404`.
</details>

<details><summary>3. What is `FUZZ` in an ffuf command?</summary>

It's the **placeholder keyword** marking where ffuf substitutes each wordlist entry. `ffuf -u http://host/FUZZ -w list.txt` requests `http://host/<word>` for every word. You can put `FUZZ` anywhere in the URL (path, parameter, header), which is why ffuf is more flexible than a dir-only tool.
</details>

## Mid

<details><summary>4. On `cr-juice`, nearly every path returned `200` at the same size. What's happening, and how do you get real results?</summary>

A **soft 404**: Juice Shop is a single-page app whose server returns the same `index.html` for any unknown path (so client-side JS can route it). Status code is meaningless because everything is `200`. You get real results by **filtering on response size** (`-fs <homepage-size>`), using `-mc` to allow-list codes, or `-ac` to let ffuf auto-calibrate the baseline. You read the behaviour first, then pick the filter.
</details>

<details><summary>5. Why add `-x php,txt,bak,zip` (gobuster) / extensions (ffuf), and what class of finding does it target?</summary>

By default a scan tries bare words (directories). Extensions make it also try `word.php`, `word.bak`, `word.zip`… which targets **leftover files** — backups, source copies, archives accidentally left in the webroot. Those are often the highest-value finds (a `config.php.bak` can leak DB creds), and a directory-only scan walks straight past them.
</details>

<details><summary>6. You have `common.txt` (~4700) and `directory-list-2.3-medium.txt` (~220k). When do you use which?</summary>

Start with **`common.txt`** — fast, covers the usual suspects, good signal-to-noise for a first pass and far quieter. Escalate to the **medium/large** list only when the quick pass is clean but you suspect more, or when depth matters more than speed/noise. Bigger wordlist = more coverage but far more requests (louder, slower) — a thorough-vs-loud trade-off, same as nmap timing.
</details>

## Advanced

<details><summary>7. Why is content discovery considered one of the "loudest" recon actions, and what does a defender actually watch for?</summary>

It fires **thousands of requests to non-existent paths from one source in seconds** — a pattern no legitimate user produces. Defenders watch for a **spike in 404s per source**, high **request-rate per IP**, requests to **scanner-known paths** (`/.git`, `/admin`, `/backup`), and tool fingerprints (user-agent, no referrer, no asset requests). A WAF rate-limits or blocks on these. It's behavioural detection — the *shape* of the traffic, not any single request.
</details>

<details><summary>8. "Security by obscurity" says hiding a file (not linking it) protects it. Why does content discovery defeat that, and what's the real fix?</summary>

Obscurity assumes nobody will *find* the unlinked path — but content discovery doesn't need a link; it **guesses** the path from a wordlist of common names, and sensitive files (`backup.zip`, `.env`, `/admin`) have predictable names. So "unlinked" ≠ "unreachable." The real fix is **don't serve what shouldn't be reachable**: remove backups/`.git`/old files from the webroot, require auth on admin paths, and return a uniform response (or 404) so discovery learns nothing — plus alert on the scan itself.
</details>

<details><summary>9. Brute-forcing *files/directories* (today) vs enumerating an *API* (what you found at `/rest`): why are these different techniques?</summary>

Directory brute-forcing guesses **names in a path tree** and reads status/size — it suits file-served apps. An API is **routes + parameters** returning structured data (JSON): you don't guess files under it, you enumerate **endpoints and their inputs** (`/rest/products/search?q=`, `/api/users/{id}`), often from the app's own JS, an OpenAPI/Swagger spec, or an API-specific wordlist. Same goal (map the surface), different structure — which is why the SPA needed a different approach than DVWA, and why APIs get their own treatment in Phase 5.
</details>

> Score yourself: Basic = you can run a scan and read codes. Mid = you handle soft-404s, extensions, and wordlist choice. Advanced = you understand the noise/detection and the files-vs-API distinction.
