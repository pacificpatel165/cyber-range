# Session 8 · Web content discovery — Notes

> Your space is **My capture** below — Claude never touches it. Send Claude your run output and it'll format a findings block here.

## My capture
<!-- Your own notes, the paths you found, pastes. -->

### Findings: cr-dvwa
<!-- path → status → what it is -->

### Findings: cr-juice
<!-- path → status → what it is (remember the soft-404 filter you used) -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `gobuster dir -u http://<t>/ -w <list> -t 30` | fast directory sweep | shows 200/301/302/403 by default; `-t` = threads (louder when higher) |
| `-x php,txt,bak,zip` | also try these extensions per word | catches leftover *files* (`.bak`, `.zip`) a dir-only scan misses |
| `ffuf -u http://<t>/FUZZ -w <list>` | same sweep, more control | `FUZZ` = where the word goes; prints status **and size** |
| `-fc 404` | filter out a status code | works on apps that send honest 404s (DVWA) |
| `-fs <n>` | filter out a response **size** | the fix for a **soft-404** (Juice Shop: everything 200, same size) |
| `-mc 200,301,302,403` | match only these codes (allow-list) | cleaner than filtering when you know what you want |
| `-ac` | auto-calibrate the soft-404 baseline | samples random paths, sets the filter for you |
| `curl -s http://<t>/ \| wc -c` | measure the homepage size | do this *before* `-fs` — don't copy a size from a doc |
| `-o /work/loot/<name>.json` | save structured hits | git-ignored; diff/automate later (S10) |
| wordlists | `/opt/seclists/Discovery/Web-Content/` | `common.txt` first (fast); `directory-list-2.3-medium.txt` for depth; `api/` for routes |

## Takeaways
- **Linked ≠ all.** A site serves far more than it links to; content discovery brute-forces the unlinked paths (admin, backups, `.git`, APIs) into view — where the real attack surface usually is.
- **Read status *and* size, not just status.** `403` = exists-but-blocked (a finding). A **soft-404** (all `200`, same size — Juice Shop's SPA) makes status useless → filter by size (`-fs`/`-ac`).
- **Look before you filter.** Run once, see how the app behaves (honest 404s vs soft-404), *then* choose `-fc` vs `-fs`. That calibration is the skill.
- **Extensions catch the prizes.** `word.bak`/`word.zip` leftovers leak secrets; a directory-only scan walks past them.
- **Files vs APIs are different games.** DVWA = guess filenames; Juice Shop's `/rest`/`/api` = enumerate routes+params (Phase 5). Same goal, different structure.
- **Loudest recon action.** Thousands of 404s from one IP = instantly detectable. Obscurity doesn't protect unlinked files — removal + authn + alerting does.
