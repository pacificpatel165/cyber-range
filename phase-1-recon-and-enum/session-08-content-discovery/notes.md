# Session 8 · Web content discovery — Notes

> Your space is **My capture** below — Claude never touches it. The **Findings** section is Claude-formatted from the run output you send.

## My capture
<!-- Your own notes, pastes, annotations. -->

---

## Findings (Claude-formatted from your 2026-10-26 run)

### cr-dvwa — content map
| Path | Status | Size | What it is / why it matters |
| --- | --- | --- | --- |
| `/config/` `/docs/` `/external/` | 301 → dir | — | **open directory listings** (confirmed: `Index of /config`) — browsable files, no auth |
| `/php.ini` | 200 | 148 | **PHP config file served** — info disclosure (reveals settings) |
| `/.gitignore` | 200 | 57 | minor info leak (hints at repo/layout) |
| `/robots.txt` | 200 | 26 | crawler hints |
| `/about.php` `/instructions.php` `/setup.php` `/login.php` | 200 | — | app pages — **`setup.php`** (install/DB-reset page) is notable |
| `/index.php` `/security.php` `/phpinfo.php` `/logout.php` | 302 → `login.php` | 0 | **auth-gated** (exist, redirect to login) — `phpinfo.php` would be a prize if it weren't gated |
| `/.htaccess` `/.htpasswd` `/.hta` `/server-status` | 403 | — | **exist but forbidden** — Apache blocks them; 403 confirms they're there |

**Headline:** `php.ini` served + three open directory listings = real info-disclosure findings.

### cr-juice — content map (after `-fs 9984`)
Homepage (soft-404) size confirmed = **9984 bytes** (`curl -s … | wc -c`). Filtering that out collapsed the flood to ~20 real responses:

| Path | Status | Size | What it is |
| --- | --- | --- | --- |
| `/ftp/` | 200 | 11328 | **open directory listing** (confirmed: "listing directory /ftp/") — downloadable files, no auth → **headline finding** |
| `/rest` `/api` `/apis` `/api/experiments[/configurations]` | 500 | ~2.4k | **live API surface** — endpoints exist, error without proper params (leads for Phase 5) |
| `/profile` `/redirect` `/restore` `/restricted` `/restaurants` … | 500 | ~1–2.5k | more routes erroring without input |
| `/promotion` | 200 | 5863 | a real page |
| `/video` `/Video` | 200 | 2.2 MB | a served video asset |
| `/assets/` `/media/` | 301 → dir | — | static asset directories |
| `/robots.txt` `/security.txt` `/.well-known/security.txt` | 200 | — | metadata files |
| `/wstat` | 200 | 0 | empty 200 |

**Headline:** open `/ftp` directory + a live REST API (`/rest`, `/api`) — exactly the "routes not files" surface S7 predicted.

### Key observations from this run
- **Soft-404 proven end-to-end:** unfiltered ffuf returned ~everything as `200 / 9984 bytes`; `-fs 9984` cut it to the real endpoints. Status alone was useless; **size** was the discriminator. (B2 → B3 lesson, confirmed.)
- **gobuster vs ffuf on a soft-404 — they behave differently:** gobuster **auto-detected the wildcard and refused to run** — *"the server returns a status code that matches … for non existing urls … set the wildcard option."* That's a safer default than ffuf, which just floods. To force gobuster through: add `-b ''` (clear the status blacklist) + filter by length, or `--wildcard`. Simplest: use `ffuf -fs`/`-ac` as you did.
- **Wordlist path:** **both** `/opt/seclists` *and* `/usr/share/seclists` exist on your box — either works (the "confirm the path first" step paid off).
- **403 = present:** every `403` on DVWA (`.htaccess`, `server-status`, …) is a *positive* — the path exists, Apache just won't serve it. Not a dead end.
- **Evidence saved (both ✓):** `/work/loot/cr-dvwa-content.json` and `/work/loot/cr-juice-content.json` (ffuf JSON, git-ignored). The juice capture holds 23 filtered hits (`/ftp`, `/rest`, `/api/experiments`, …) — structured and diffable, ready to feed S10 automation.
- **Defender view (C3):** each scan was thousands of requests from one IP in seconds (the juice run logged 113–131 errors over ~28 s at 40–55 req/s). That 404/soft-200 burst is the single loudest thing you've done — instantly WAF/IDS-visible. Obscurity didn't hide `/ftp` or `php.ini`; **removal + auth + alerting** would.

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `gobuster dir -u http://<t>/ -w <list> -t 30` | fast directory sweep | **aborts on a soft-404 wildcard** (Juice Shop) — add `-b ''`/`--wildcard`, or switch to ffuf |
| `-x php,txt,bak,zip` | also try these extensions per word | catches leftover *files* (`.bak`, `.zip`) a dir-only scan misses |
| `ffuf -u http://<t>/FUZZ -w <list>` | same sweep, more control | `FUZZ` = where the word goes; prints status **and size** |
| `-fc 404` | filter out a status code | works on apps that send honest 404s (DVWA) |
| `-fs <n>` | filter out a response **size** | the fix for a **soft-404** (Juice Shop: everything 200, same 9984 bytes) |
| `-mc 200,301,302,403` | match only these codes (allow-list) | cleaner than filtering when you know what you want |
| `-ac` | auto-calibrate the soft-404 baseline | samples random paths, sets the filter for you |
| `curl -s http://<t>/ \| wc -c` | measure the homepage size | do this *before* `-fs` — you measured **9984** |
| `-o /work/loot/<name>.json` | save structured hits | git-ignored; diff/automate later (S10) |
| wordlists | `/opt/seclists/Discovery/Web-Content/` **or** `/usr/share/seclists/...` | `common.txt` (4749 lines) first; `DirBuster-…-medium` for depth; `api/` for routes |

## Takeaways
- **Linked ≠ all.** Content discovery brute-forces the unlinked paths into view — `/ftp`, `php.ini`, `/rest` were all found, none linked.
- **Read status *and* size.** `403` = exists-but-blocked (a finding). A **soft-404** (all `200`, same size) makes status useless → filter by size (`-fs`/`-ac`).
- **Tools differ on soft-404s:** gobuster refuses (safe default); ffuf floods and you filter. Know both.
- **Look before you filter.** You ran once (saw the 9984-byte flood), measured the homepage, *then* filtered. That calibration is the skill.
- **Files vs APIs are different games.** DVWA = guess filenames (`php.ini`, `setup.php`); Juice Shop's `/rest`/`/api` = enumerate routes+params (Phase 5). Same goal, different structure.
- **Loudest recon action.** Thousands of requests from one IP = instantly detectable. Obscurity didn't protect `/ftp` or `php.ini`; removal + authn + alerting does.
