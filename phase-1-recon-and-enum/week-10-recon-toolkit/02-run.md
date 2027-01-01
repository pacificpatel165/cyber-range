# Week 10 · Recon toolkit: Run (the mission)

> **Scope:** only `cr-dvwa` and `cr-juice`, your own containers. The toolkit refuses anything else.
>
> **Two windows this week.** Both start in your normal Ubuntu window (user `pingp`), with Docker Desktop running.
> - **Kali** = inside `cr-attacker`, after `attack.sh`. The prompt shows `attacker`.
> - **WSL** = a second Ubuntu tab, in the repo folder.

> **🔄 Start clean (only if the lab behaves oddly).** In the **Ubuntu** window, in the repo folder:
> ```bash
> bash labs/lab-reset.sh          # shows what it would remove
> bash labs/lab-reset.sh --yes    # removes it
> bash labs/range-up.sh
> ```
> Then open DVWA in your browser and choose **Create / Reset Database**. Your files and saved scans stay. The reset also undoes the directory listing fix from Part C, so you can practise it again.

---

## Contents

- [Part A: get ready, then try to break the rules (~8 min)](#part-a-get-ready-then-try-to-break-the-rules-8-min)
  - [A1. Start the range](#a1-start-the-range)
  - [A2. Check the tools and run the tests](#a2-check-the-tools-and-run-the-tests)
  - [A3. Ask for a target you must not scan](#a3-ask-for-a-target-you-must-not-scan)
- [Part B: scan both targets (~12 min)](#part-b-scan-both-targets-12-min)
  - [B1. The scan](#b1-the-scan)
  - [B2. Read the report like a reviewer](#b2-read-the-report-like-a-reviewer)
  - [B3. The commands inside, flag by flag](#b3-the-commands-inside-flag-by-flag)
- [Part C: fix one finding and prove it (~10 min)](#part-c-fix-one-finding-and-prove-it-10-min)
  - [C1. Turn off directory listing](#c1-turn-off-directory-listing)
  - [C2. Scan again and compare](#c2-scan-again-and-compare)
- [Part D: catch the scanner (~5 min)](#part-d-catch-the-scanner-5-min)
- [Part E: finish the Phase 1 deliverable (~5 min)](#part-e-finish-the-phase-1-deliverable-5-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 35 seconds), then type it yourself**

![Terminal replay. Week 10: scan, fix, scan, compare](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A: get ready, then try to break the rules (~8 min)

### A1. Start the range
**WSL:**
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
bash labs/range-up.sh
bash labs/attack.sh          # this window is now Kali
```

> **`ports are not available ... 3000`?** Another program uses that port, often Grafana. `range-up.sh` now picks 3300 by itself. In Kali nothing changes: the target is still `cr-juice:3000`.

### A2. Check the tools and run the tests
**Kali:**
```bash
python3 recon-toolkit/recon.py check
python3 recon-toolkit/test_recon.py
```
> ✅ **You should see** a path for `nmap` and `ffuf`, the word list, the scope (`cr-dvwa`, `cr-juice` and `cr-mystery`, next week's target), and then `Ran 18 tests` and `OK`.

The tests need no targets. They use fake answers, so they still work on a plane.

### A3. Ask for a target you must not scan
**Kali:**
```bash
python3 recon-toolkit/recon.py scan example.com
python3 recon-toolkit/recon.py scan cr-dvwa example.com
```
> ✅ **You should see** `REFUSED: 'example.com' is not in scope.txt. Nothing was scanned.` **both times**. In the second command `cr-dvwa` is allowed, but one bad name stops everything, so a typo cannot half-run.

---

## Part B: scan both targets (~12 min)

### B1. The scan
**Kali:**
```bash
python3 recon-toolkit/recon.py scan cr-dvwa cr-juice
```
> ✅ **You should see** one line for each step, then the report path:
> ```
> cr-dvwa (172.19.0.4)
>   ports             ok
>   services          ok
>   web:80            ok
>   content:80        ok
>   1 open port(s), 5 finding(s)
>   report: loot/recon/cr-dvwa/20261231-120407.md
> ```
> Content discovery is the slow step: a few minutes at most. Your address and counts may differ.

### B2. Read the report like a reviewer
**Kali** (press `q` to leave `less`):
```bash
less $(ls -t loot/recon/cr-dvwa/*.md | head -1)
less $(ls -t loot/recon/cr-juice/*.md | head -1)
```
- `ls -t` lists the newest file first, and `head -1` keeps only that one.

Now compare with what you found **by hand**. This is how you test a tool.

| You found by hand | Look in the report for |
| --- | --- |
| Week 7: `PHPSESSID` without HttpOnly | Findings, port 80 |
| Week 7: open CORS (Cross-Origin Resource Sharing) on Juice Shop | Findings, port 3000 |
| Week 7: nmap said `ppp?` | Open ports: `not confirmed`, but "Speaks HTTP: yes" |
| Week 8: `/config`, `/docs`, `/external` list their files | "Lists files" column |
| Week 8: `/php.ini` is public | Findings, port 80 |
| Week 8: Juice Shop answers 200 for everything | "Unknown paths: soft 404", with the size filter |

> ✅ **Write in `notes.md`:** one thing the tool found that you missed, or one thing you found that it missed. Both answers are useful.

### B3. The commands inside, flag by flag

**Ports:** `nmap -Pn -n -p- --min-rate 1000 -oX - <ip>`

| Flag | Meaning |
| --- | --- |
| `-Pn` | Skip the "is it alive?" test. We already know the container runs |
| `-n` | No DNS (Domain Name System) lookups, so it is faster |
| `-p-` | All 65535 ports |
| `--min-rate 1000` | At least 1000 packets each second. Fine in a lab, rude on a real network |
| `-oX -` | Write XML (Extensible Markup Language), and `-` means "to the screen". Python reads that. Never parse the pretty text output, because its layout can change |

**Services:** the same, with `-sV -p 80`. Version probes are slow, so they run only on the open ports.

**Content:** `ffuf -s -u http://<ip>:80/FUZZ -w common.txt -mc all -fc 404 -t 20 -of json -o out.json`

| Flag | Meaning |
| --- | --- |
| `-s` | Silent: no banner |
| `-mc all` | Match every status code. ffuf's default list would hide some |
| `-fc 404` | Filter out 404. For a soft 404 the toolkit uses `-fs <size>` instead |
| `-t 20` | 20 requests at once, gentler than ffuf's default of 40 |
| `-of json -o` | Save structured results |

**How does it choose the filter?** Before ffuf starts, the toolkit asks for three random paths that cannot exist, and reads the replies. See `not_found_filter` in `recon.py`. You did the same by hand with `wc -c` in Week 8.

---

## Part C: fix one finding and prove it (~10 min)

### C1. Turn off directory listing
> ⚠️ **Wait** until the scan in Part B has printed its report line. The first scan is your "before" picture. If you fix the target while it runs, there is no clean "before", and the diff shows nothing.

**WSL** (the second tab, not Kali):
```bash
docker exec cr-dvwa a2dismod -f autoindex
docker exec cr-dvwa apache2ctl configtest
docker exec cr-dvwa apache2ctl graceful
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8080/config/
```
- `a2dismod` switches an Apache module off. `autoindex` is the module that writes the "Index of" pages. `-f` forces it, because Apache warns that the module is a standard one.
- `configtest` checks the settings **before** you reload. Only go on if it says `Syntax OK`.
- `graceful` reloads without cutting open connections.

> ✅ **You should see** `403` or `404` from the last command. Before the fix it was `200`.

### C2. Scan again and compare
**Kali:**
```bash
python3 recon-toolkit/recon.py scan cr-dvwa
python3 recon-toolkit/recon.py diff cr-dvwa
```
> ✅ **You should see** your fix, and only your fix:
> ```
> ~ path:80 /config  301 lists files  ->  301
> ~ path:80 /docs  301 lists files  ->  301
> ~ path:80 /external  301 lists files  ->  301
> - finding: Folders list their files | port 80: /config, /docs, /external
> ```
> 🎉 **This is the win of the week.** You can show a manager four lines that prove a fix works.

How to read it: `+` is new, `-` is gone, `~` changed, `?` is unknown because a step failed.

> ⚠️ **"Gone" is not always "fixed".** If somebody stops the web server, every finding also disappears. Look for a `- port 80` line first.

Put the range back for later weeks (**WSL**):
```bash
docker exec cr-dvwa a2enmod autoindex && docker exec cr-dvwa apache2ctl graceful
```

---

## Part D: catch the scanner (~5 min)
Sit in the target's chair. **WSL:**
```bash
docker exec cr-dvwa cat /var/log/apache2/access.log | python3 recon-toolkit/who_scanned.py
```
> ✅ **You should see** an `ALERT` line with the address of `cr-attacker`, the minute, and a count far above 30.
> No alert? On some builds that file is empty. Use `docker logs cr-dvwa 2>/dev/null | python3 recon-toolkit/who_scanned.py`.

It does not look at the program's name, because a scanner can send any name. It counts what a scan cannot hide: many **different missing paths**, from one address, in one minute.

---

## Part E: finish the Phase 1 deliverable (~5 min)
**WSL:**
```bash
cp "$(ls -t loot/recon/cr-dvwa/*.md | head -1)" recon-toolkit/sample-report/my-cr-dvwa.md
grep -Ei 'password|token|secret|key' recon-toolkit/sample-report/my-cr-dvwa.md
```
> ✅ **You should see** the `grep` print nothing private. A path name such as `/passwords` is fine: it is a finding, not a password. Read the whole report once before you commit it. The files in `loot/` stay out of Git.

---

## What "done" looks like
One command profiles a target. One command proves a fix. You can say why a failed step must never look like an empty result, and you can spot your own scan from the other side. **Phase 1 has its deliverable: `recon-toolkit/` with your own report.**
