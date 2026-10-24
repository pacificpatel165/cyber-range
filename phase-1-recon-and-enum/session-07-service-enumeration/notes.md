# Session 7 · Service enumeration — Notes

> Your space is **My capture** below — Claude never touches it. The **Service profiles** section is Claude-formatted from the run output you send.

## My capture
<!-- Your own notes, pastes, annotations. -->

---

## Service profiles (Claude-formatted from your 2026-10-24 run)
_Your raw scan output, distilled into the profile schema. Copy any of this into **My capture** if you want to annotate it yourself._

### cr-dvwa — 172.19.0.4
| Field | Finding |
| --- | --- |
| Open ports | `80/tcp` (full `-p-` sweep; 65534 closed) |
| Service | **Apache httpd 2.4.25 (Debian)** — nmap confirmed (`method=probed conf=10`) |
| App stack | **PHP**; app = **DVWA v1.10 \*Development\*** (whatweb title on `/login.php`) |
| HTTP methods | `GET, HEAD, POST, OPTIONS` (`http-methods`) |
| Interesting paths | `/` → **302** → `login.php`; and via `http-enum`: `/login.php`, `/robots.txt`, `/.gitignore`, `/config/`, `/docs/`, `/external/`. `robots.txt` = `User-agent: *  Disallow: /` (blocks crawlers, no *specific* leak) |
| Cookies | `PHPSESSID` (**no** HttpOnly, **no** Secure), `security=low` |
| Header posture | leaks `Server:` version; caching headers only (`Expires 1981`, `Cache-Control no-store`). **Missing:** CSP, X-Frame-Options, X-Content-Type-Options, HSTS |
| Evidence | `/work/loot/cr-dvwa-s7.{nmap,gnmap,xml}` |
| Read | classic **LAMP**, verbose banner + unhardened headers → textbook attack surface |

### cr-juice — 172.19.0.3
| Field | Finding |
| --- | --- |
| Open ports | `3000/tcp` (full `-p-` sweep; 65534 closed) |
| Service | nmap **could not identify** → shows **`ppp?`** (probed, unrecognised). **Actual = HTTP, OWASP Juice Shop** (Node/Express) — confirmed by `whatweb` + `curl`, **not** nmap |
| App stack | `HTML5`, JavaScript **ES modules** (`Script[module]`) → modern **SPA (Angular)** on a Node/Express backend |
| HTTP methods | `GET, HEAD, PUT, PATCH, POST, DELETE` (from the `OPTIONS` response → `Access-Control-Allow-Methods`) — full **REST** verbs, incl. `PUT`/`DELETE` |
| Interesting | **`Access-Control-Allow-Origin: *`** → wide-open **CORS** (a real finding); `X-Recruiting: /#/jobs` (app easter-egg header); routes are **client-side** `/#/…`, not files → directory enumeration finds little |
| Cookies | none set on `/` (token-based app) |
| Header posture | **sets** `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Feature-Policy: payment 'self'`; **no `Server:`** header (Express doesn't advertise) — better than DVWA here. **Missing:** CSP, HSTS |
| Evidence | **not yet saved** — re-run `nmap -sV -p- -oA /work/loot/cr-juice-s7 cr-juice`, and *also* save `whatweb`/`curl` output (nmap can't ID it, so the `.xml` won't hold the real service) |
| Read | modern **Node SPA**; leaner banner + some headers set, but **open CORS + full REST verbs** = API-focused attack surface |

### DVWA vs Juice Shop — the contrast that matters
| | cr-dvwa (LAMP) | cr-juice (Node SPA) |
| --- | --- | --- |
| nmap `-sV` | identifies `Apache 2.4.25` | **can't** identify → `ppp?` |
| `Server:` banner | leaks version | none |
| Security headers | none | nosniff + X-Frame-Options + Feature-Policy |
| Attack surface | files/paths on disk | API routes + client-side JS |
| CORS | n/a | **wide open (`*`)** |

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `nmap -p- <t>` | scan all 65535 ports | default is only top-1000; `-p-` so nothing hides on a high port |
| `nmap -sV -p <n> <t>` | probe + try to identify service/version | **a modern app may still come back `ppp?`** (probed but unrecognised) — then don't rely on nmap's service scripts |
| `shortport.http` (NSE portrule) | "run only on HTTP ports" | keys off nmap's *service label*; if nmap couldn't ID the port (`ppp?`), http scripts **skip even with `-sV`** |
| `whatweb http://<t>[:port]/` | fingerprint the tech stack | works regardless of nmap's label — it just speaks HTTP; `-a 1` passive / `-a 3` aggressive |
| `curl -I http://<t>/` | raw response headers (HEAD) | the ground truth — and the fallback when nmap/NSE can't see the service |
| `curl -s http://<t>/robots.txt` | the owner's "don't index" list | may hand you paths — or (like DVWA) just `Disallow: /`, which leaks nothing specific |
| `-oA /work/loot/<name>` | save .nmap/.gnmap/.xml evidence | git-ignored; for an unrecognised service also save whatweb/curl output separately |

## Takeaways
- **Scanning ≠ enumeration.** Scanning = "what ports are open"; enumeration = "what exactly is it + what does it expose." Findings come from enumeration.
- **`-sV` first on odd ports — but it's not magic.** It *probes*, yet nmap can't always *name* a modern app (`ppp?`). When it can't, the `http-*` scripts skip, and you **pivot to HTTP-native tools** (`whatweb`/`curl`/`nikto`) that don't need nmap's label. That pivot is the real skill.
- **Layer the tools:** `-sV` (version) → `whatweb` (stack) → NSE (behaviour, *when nmap IDs it*) → `curl` (ground truth). When one tool goes blind (nmap on cr-juice), another sees fine.
- **Read the stack:** Apache/PHP = find *files/paths*; Node/Express SPA = find *routes/APIs* (and it advertises less, but watch for open CORS + broad REST verbs).
- **Enumeration is the loud phase:** `-p-` + `-sV` + HTTP burst from one IP is textbook-detectable. Thorough and loud are the same thing — tune `-T`/scope to the engagement.
- **Output is a profile, not scrollback:** ports / service / stack / methods / interesting / headers / evidence — the schema S10 will automate.
