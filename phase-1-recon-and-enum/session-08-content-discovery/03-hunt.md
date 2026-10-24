# Session 8 · Web content discovery — Hunt (your turn)

You drive. Map `cr-juice`'s hidden content and come back with real leads — the soft-404 is yours to beat.

## The task
`cr-juice` is a single-page app, so directory brute-forcing fights the soft-404 the whole way. Get past it, find the **non-HTML endpoints** Juice Shop exposes, and identify at least one that's a genuine finding.

## Success criteria
- [ ] Run a wordlist scan against `cr-juice:3000` and confirm the **soft-404** (nearly all paths `200`, same size). What size is the homepage?
- [ ] Filter it out (`-fs` or `-ac`) and list the paths that **survive** the filter.
- [ ] Fetch `/ftp/` — what is it, and why is it a finding?
- [ ] Find the app's **API base** (a `/rest` or `/api` style path). How is an API endpoint different from a page you'd brute-force?
- [ ] Write each surviving path into `notes.md` as `path → status → what it is`.

## Hints

<details><summary>Hint 1 — beat the soft-404</summary>

```bash
curl -s http://cr-juice:3000/ | wc -c                 # learn the homepage size first
ffuf -u http://cr-juice:3000/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt -fs <that-size>
# or let ffuf work it out:
ffuf -u http://cr-juice:3000/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt -ac
```
Don't copy a size from the doc — measure *your* homepage, because the byte count changes between builds.

</details>

<details><summary>Hint 2 — API paths need a different wordlist</summary>

A generic web-content list finds directories; API routes live under their own names. Try an API-flavoured list and look for a base path:
```bash
ls /opt/seclists/Discovery/Web-Content/ | grep -i api
ffuf -u http://cr-juice:3000/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt -fs <size> | grep -Ei 'rest|api|ftp|metrics'
```
An API endpoint returns **data** (JSON), not a page — so you enumerate *its* sub-paths next (`/rest/products`, `/api/...`), a different game from directory brute-forcing.

</details>

<details><summary>Answer check</summary>

- **Soft-404:** yes — the Angular app returns its `index.html` (one fixed size, often ~9–10 KB) for any unknown path, so unfiltered ffuf shows almost everything as `200`. Measuring the homepage size and filtering it (`-fs`) or `-ac` is the only way through.
- **Surviving paths (typical Juice Shop):** `ftp`, `rest`, `api`, `metrics`, `robots.txt`, `assets`, `sitemap.xml` — content/sizes vary by version, so trust *your* filtered list.
- **`/ftp/`:** an **open directory listing** serving real files (legal docs, and famously some files that shouldn't be there) — a textbook "exposed files" finding. Being browsable with no auth is the issue.
- **API base (`/rest`, `/api`):** returns JSON, not HTML. It's different because you don't brute-force *files* under it — you enumerate **routes/parameters** (`/rest/products/search?q=`), which is Phase 5 web-vuln territory. Finding the base now is the recon that sets that up.

</details>

> **The lesson:** content discovery on a modern SPA isn't "run gobuster" — it's *read the app's behaviour, pick the filter that fits, and separate pages from APIs*. You beat a real soft-404 and came out with concrete endpoints, not a wall of 200s.
