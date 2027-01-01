# Week 11 · Mystery box: Run (the mission)

> **Scope:** only `cr-mystery`, `cr-dvwa` and `cr-juice`, all yours.
>
> **Two windows.** Both start in your normal Ubuntu window (user `pingp`), with Docker Desktop running.
> - **Kali** = inside `cr-attacker`, after `attack.sh`.
> - **WSL** = a second Ubuntu tab, in the repo folder.

> **🔄 Start clean (only if the lab behaves oddly).** In the **Ubuntu** window, in the repo folder:
> ```bash
> bash labs/lab-reset.sh          # shows what it would remove
> bash labs/lab-reset.sh --yes    # removes it
> bash labs/range-up.sh
> ```
> Then open DVWA in your browser and choose **Create / Reset Database**. Your files and saved scans stay. It removes `cr-mystery` too: start it again as this week describes.

---

## Contents

- [Part A: warm up from memory (~8 min)](#part-a-warm-up-from-memory-8-min)
- [Part B: start the box (~4 min)](#part-b-start-the-box-4-min)
- [Part C: the hunt (30 to 60 min)](#part-c-the-hunt-30-to-60-min)
- [Part D: retest the owner's fixes (~10 min)](#part-d-retest-the-owners-fixes-10-min)
- [Part E: the owner's side (~4 min)](#part-e-the-owners-side-4-min)
- [Part F: close Phase 1 (~5 min)](#part-f-close-phase-1-5-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 How the exam works (about 25 seconds, no spoilers)**

![Terminal replay. Week 11: how the exam works](img/replay.gif)

_Shortened replay. Your output will differ in detail._

**🎬 Watch it first (about 20 seconds), then type it yourself**

![Terminal replay. Week 11: how the exam works](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A: warm up from memory (~8 min)

**WSL:**
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
bash labs/range-up.sh
bash labs/attack.sh          # this window is now Kali
```
Now do these in **Kali** without opening your notes. Open the answer only after you have tried.

| # | Task | From |
| --- | --- | --- |
| 1 | Scan **all** TCP ports of `cr-juice` | Week 5 |
| 2 | Run one nmap script against port 80 of `cr-dvwa` | Week 6 |
| 3 | Show only the response headers of `cr-dvwa` | Week 7 |
| 4 | Measure the size of an unknown page on `cr-juice` | Week 8 |
| 5 | Say which is active: `whois`, a crt.sh search, a zone transfer | Week 9 |

<details><summary>Answers</summary>

```bash
nmap -p- cr-juice                                        # 1: -p- is all 65535 ports
nmap -p80 --script http-title cr-dvwa                    # 2: any http script is fine
curl -sI http://cr-dvwa/                                 # 3: -s quiet, -I headers only
curl -s http://cr-juice:3000/no-such-page | wc -c        # 4: wc -c counts bytes
```
5: the zone transfer, because it talks to the target's own nameserver.

</details>

> ✅ **Four or five right?** Go on. **Fewer?** Repeat that week's Part B first. It takes ten minutes, and the hunt will feel much easier.
>
> Week 9 not done yet? You can do this week first. Nothing here needs it.

---

## Part B: start the box (~4 min)

**WSL:**
```bash
bash labs/mystery-up.sh
```
> ✅ **You should see** `cr-mystery is up`. The first start downloads a small Python image.

**Kali:**
```bash
python3 recon-toolkit/recon.py check
python3 labs/mystery/check_flags.py 'CR{just_a_test}'
```
> ✅ **You should see** `cr-mystery` in the scope line, then `no   CR{just_a_test}` and `0 of 5 flags`.
> Keep the **single quotes**. The checker holds only hashes, so you can read it without spoiling anything.

**WSL:** make your own findings file.
```bash
cd phase-1-recon-and-enum/week-11-mystery-box
cp findings-template.md my-findings.md && cd -
```

---

## Part C: the hunt (30 to 60 min)
Open **[03-hunt.md](03-hunt.md)** and find the five flags. Come back here when you have them, or when you have used all the hints.

---

## Part D: retest the owner's fixes (~10 min)

You sent your findings. A week later the owner writes: *"All five are fixed. Please confirm."*

**Before you start,** save a scan of the original in **Kali**, unless you already have one:
```bash
ls loot/recon/cr-mystery/*.json || python3 recon-toolkit/recon.py scan cr-mystery
```
**WSL:** start the version with the owner's changes.
```bash
bash labs/mystery-up.sh fixed
```
**Kali:**
```bash
python3 recon-toolkit/recon.py scan cr-mystery
python3 recon-toolkit/recon.py diff cr-mystery
```
> ✅ **You should see** lines with `-` and `~`. It looks good. **Do not write "confirmed" yet.**

Repeat the exact step that gave you **each** flag, one by one, and fill the "Retest" column in `my-findings.md`.

<details><summary>Answer: open only after you have tested all five</summary>

**Four are fixed. One is not:** the old settings file can still be downloaded.
```bash
curl -s http://cr-mystery:18080/old/site.conf.bak
```
The owner hid the **list** (`/old/` now answers 403), but the **file** is still there. The diff could not see it, because that file name was never in the word list.

**The lesson:** a clean diff means "nothing changed in what the tool looks at". A retest repeats **your evidence**, one finding at a time. Testers find half-fixes like this all the time.

</details>

---

## Part E: the owner's side (~4 min)
**WSL:**
```bash
docker logs cr-mystery 2>&1 | python3 recon-toolkit/who_scanned.py
```
> ✅ **You should see** `ALERT` and a count in the thousands.

Now think about what is **not** in this log. It is a web log. One flag came from a service that never speaks HTTP, and another from a different protocol. Nobody would see those visits here. Write one line about it in your notes.

---

## Part F: close Phase 1 (~5 min)

**WSL:** clean up.
```bash
bash labs/mystery-down.sh
```
Run this **before** `range-down.sh`, or Docker cannot remove the network.

Tick what is true:
- [ ] I can scan TCP and UDP, and I can say what open, closed and filtered mean.
- [ ] I can name a service when nmap cannot.
- [ ] I measure "not found" before I trust a content scan.
- [ ] I can say where passive ends and active begins (Week 9).
- [ ] My own report is in `recon-toolkit/sample-report/` (Week 10, Part E).
- [ ] I found a fix that was not a fix.

Then set Weeks 9, 10 and 11 to **Done** in `PROGRESS.md`, if they are.

**Optional, on TryHackMe:** [Active Reconnaissance](https://tryhackme.com/room/activerecon), [Passive Reconnaissance](https://tryhackme.com/room/passiverecon) or [Nmap](https://tryhackme.com/room/furthernmap). You need an account. Free access can change, so check the room page. Scan only the machine the room gives you.

---

## What "done" looks like
Five flags, five findings with evidence and a fix, and one honest retest. You worked on a target nobody explained to you. **Phase 1 is complete.** Next is Phase 2: what people give away about themselves, and how to protect them.
