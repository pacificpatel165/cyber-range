# Week 8 · Web content discovery — Run (the mission)

> **Scope:** your own `cr-dvwa` / `cr-juice`, from inside `cr-attacker`. Start the range + enter the box first:
> ```bash
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-up.sh
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/attack.sh      # now you're root@attacker
> ```
> Every step runs **inside the attacker box**, where targets resolve by name.

> **🔄 Start clean (only if the lab behaves oddly).** In the **Ubuntu** window, in the repo folder:
> ```bash
> bash labs/lab-reset.sh          # shows what it would remove
> bash labs/lab-reset.sh --yes    # removes it
> bash labs/range-up.sh
> ```
> Then open DVWA in your browser and choose **Create / Reset Database**. Your files and saved scans stay.

---

## Contents

- [Part A — first sweep with gobuster (~12 min)](#part-a--first-sweep-with-gobuster-12-min)
  - [A1. Pick a wordlist (confirm the path first) (~3 min)](#a1-pick-a-wordlist-confirm-the-path-first-3-min)
  - [A2. Run gobuster against DVWA (~5 min)](#a2-run-gobuster-against-dvwa-5-min)
  - [A3. Add file extensions (~4 min)](#a3-add-file-extensions-4-min)
- [Part B — ffuf, and the soft-404 trap (~20 min)](#part-b--ffuf-and-the-soft-404-trap-20-min)
  - [B1. The same scan in ffuf (~4 min)](#b1-the-same-scan-in-ffuf-4-min)
  - [B2. Point it at Juice Shop — watch everything "match" (~8 min)](#b2-point-it-at-juice-shop--watch-everything-match-8-min)
  - [B3. Filter by size to cut through the soft-404 (~8 min)](#b3-filter-by-size-to-cut-through-the-soft-404-8-min)
- [Part C — interpret, win, and the defender's view (~13 min)](#part-c--interpret-win-and-the-defenders-view-13-min)
  - [C1. Turn hits into leads (~5 min)](#c1-turn-hits-into-leads-5-min)
  - [C2. Save the evidence (~3 min)](#c2-save-the-evidence-3-min)
  - [C3. The defender's view — this is the loudest thing yet (~5 min)](#c3-the-defenders-view--this-is-the-loudest-thing-yet-5-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 25 seconds), then type it yourself**

![Terminal replay. Week 8: beating the soft 404](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A — first sweep with gobuster (~12 min)

### A1. Pick a wordlist (confirm the path first) (~3 min)
Content discovery is only as good as its wordlist. SecLists is baked into the attacker box — confirm where, then start small:
```bash
ls /opt/seclists/Discovery/Web-Content/ | head        # confirm the path (may be /usr/share/seclists on some builds)
wc -l /opt/seclists/Discovery/Web-Content/common.txt   # ~4700 common web paths — a good first pass
```
> ✅ **You should see** the `Web-Content` directory listing and a line count. Start with `common.txt` (fast); save the giant `directory-list-2.3-medium.txt` for a deeper pass. If the path differs, set it once: `WL=/opt/seclists/Discovery/Web-Content` and reuse `$WL/...`.

### A2. Run gobuster against DVWA (~5 min)
```bash
gobuster dir -u http://cr-dvwa/ -w /opt/seclists/Discovery/Web-Content/common.txt -t 30
```
> ✅ **You should see** hits printed with their **status codes** — read them, don't just collect them:

| Status | Means | Example on DVWA |
| --- | --- | --- |
| `200` | exists, served | a readable page/file |
| `301`/`302` | redirect (usually exists) | `/` → `login.php` |
| `403` | **exists but forbidden** — still a finding | a protected dir |
| (filtered out) | `404` not found | the silent majority |

`403` is the one beginners ignore — it means *the path is real*, the server just won't serve it to you. That's a lead, not a dead end.

### A3. Add file extensions (~4 min)
Directories aren't everything — forgotten **files** (`config.php.bak`, `backup.zip`) are the real prizes. Tell gobuster to try extensions on each word:
```bash
gobuster dir -u http://cr-dvwa/ -w /opt/seclists/Discovery/Web-Content/common.txt -x php,txt,bak,zip -t 30
```
> ✅ **You should see** the wordlist now tried as `word`, `word.php`, `word.txt`… — more requests, but it's how you catch a leftover `.bak` or `.zip` a directory-only scan walks right past.

---

## Part B — ffuf, and the soft-404 trap (~20 min)
`gobuster` is fast; `ffuf` gives **control** — and you'll need it, because `cr-juice` breaks the "404 = not found" assumption.

### B1. The same scan in ffuf (~4 min)
`ffuf` marks the injection point with the keyword **`FUZZ`**:
```bash
ffuf -u http://cr-dvwa/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt
```
> ✅ **You should see** the same kind of hits as gobuster, each with its status and **size** (bytes). That `Size` column is the tool you need for Part B2 — hold onto it.

### B2. Point it at Juice Shop — watch everything "match" (~8 min)
```bash
ffuf -u http://cr-juice:3000/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt
```
> ✅ **You should see a flood** — nearly *every* word returns **`200`**, all the **same size** (~9984 bytes). That's not thousands of real pages. Juice Shop is a **single-page app**: its server answers *any* unknown path with the same `index.html` so the browser's JavaScript can route it (a "**soft 404**" — looks found, isn't). **Status alone is now useless.** This is the exact moment the skill becomes *reading*, not running.

### B3. Filter by size to cut through the soft-404 (~8 min)
The real paths are the ones whose response **differs** from that ~9984-byte homepage. Filter it out:
```bash
ffuf -u http://cr-juice:3000/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt -fs 9984
```
> ✅ **You should see** the flood collapse to a **handful** of paths whose size ≠ the homepage — the *actual* endpoints (e.g. `ftp`, `rest`, `metrics`, `robots.txt`). (Use the size *you* saw in B2, not 9984 blindly — confirm it with `curl -s http://cr-juice:3000/ | wc -c`.) Options that do the same job:

| Flag | Does |
| --- | --- |
| `-fs 9984` | **filter** out responses of this size (what you used) |
| `-fc 404` | filter out a status code (works when the app *does* send 404s, like DVWA) |
| `-mc 200,301,302,403` | **match** only these codes (allow-list instead of block-list) |
| `-ac` | **auto-calibrate** — ffuf samples a few random paths to learn the soft-404 and filters it for you |

**The lesson:** `-fc 404` works on DVWA (clean 404s); `cr-juice` needs `-fs`/`-ac`. You pick the filter from how the app behaves — which is why you *looked* in B2 before filtering in B3.

---

## Part C — interpret, win, and the defender's view (~13 min)

### C1. Turn hits into leads (~5 min)
A status code isn't a finding yet — decide what each hit *is*. Fetch the interesting ones:
```bash
curl -s http://cr-juice:3000/ftp/ | head -40        # a directory listing? a file index?
curl -s http://cr-dvwa/config/ | head               # what's in the 'interesting' dir from W7?
```
> ✅ **You should see / note:** for each notable hit, write one line in `notes.md` — path, status, and *what it is* ("`/ftp/` → open directory listing with downloadable files" is a finding; "`/rest/` → API base" is a lead for later). Content discovery's output is a **ranked list of leads**, not a wall of 200s.

### C2. Save the evidence (~3 min)
```bash
mkdir -p /work/loot
ffuf -u http://cr-dvwa/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt -o /work/loot/cr-dvwa-content.json
```
> ✅ **You should see** a JSON report in `/work/loot/` (git-ignored) — structured hits you can diff or feed into automation later (W10).

### C3. The defender's view — this is the loudest thing yet (~5 min)
A wordlist scan is **thousands of requests to paths no human would type, almost all 404 (or soft-200), from one source, in seconds.** It is the single most obvious thing in an access log.
> ✅ **You should see / note:** write one line in `notes.md` — "content discovery = thousands of 404s to wordlist paths from one IP → a defender spots it instantly on 404-rate + request-rate; a WAF rate-limits or blocks it. Defence isn't hiding files (obscurity) — it's **removing** the backup/`.git`/admin that shouldn't be reachable, and alerting on the scan." Obscurity fails because this tool *is* the counter to obscurity.

---

## What "done" looks like
You can take a web target and **map the content it never linked to** — run a wordlist with gobuster/ffuf, add extensions, and crucially **read status + size to separate real hits from noise**, including beating the soft-404 that made every Juice Shop path "match." You found at least one genuinely hidden path and logged it as a lead. Next week (W9) shifts to *passive* recon — DNS and subdomains — the quiet half you do *before* making this much noise.
