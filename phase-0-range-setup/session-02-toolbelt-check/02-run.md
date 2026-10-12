# Session 2 · Toolbelt check — Run

> **No targets.** Inspect + install on your own box. ~30 min. If you're on Kali, most of this is already present — you're just confirming.

## Part A — the quick win: one-shot check (~10 min)

### A1. Run the checker (~5 min)
`check-toolbelt.sh` in this folder prints, for each tool, whether it's installed and its version.

```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range/phase-0-range-setup/session-02-toolbelt-check
bash check-toolbelt.sh
```
> ✅ **You should see:** a table of tools, each marked `OK <version>` or `MISSING`. Most should be `OK` on Kali.

### A2. Read the gaps (~5 min)
Note every `MISSING` line. That's your install list for Part B.

> ✅ **You should see:** a short (ideally empty) list of missing tools.

---

## Part B — fill the gaps (~15 min)

### B1. Install from apt (most tools) (~10 min)
On Kali/Ubuntu, install whatever was missing. Example — trim to only what you need:

```bash
sudo apt update
sudo apt install -y nmap ffuf gobuster nikto sqlmap hydra john wireshark tshark exiftool
```
> ✅ **You should see:** apt completes without error. Re-run `bash check-toolbelt.sh` — those lines should flip to `OK`.

### B2. Tools that aren't in apt (~5 min)
`nuclei` and `hashcat` sometimes need a direct install:

```bash
# nuclei (Go-based; if 'go' is present)
which nuclei || go install -v github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest
# hashcat
which hashcat || sudo apt install -y hashcat
# Burp Suite Community: run 'burpsuite' once to launch the GUI and confirm it opens.
```
> ✅ **You should see:** `nuclei -version` and `hashcat --version` both print. Launch `burpsuite` once — it should open the GUI (you'll configure it properly in Phase 3).

---

## Part C — record it (~5 min)

### C1. Save your toolbelt baseline
```bash
bash check-toolbelt.sh | tee toolbelt-baseline.txt
git add phase-0-range-setup/session-02-toolbelt-check/toolbelt-baseline.txt
git commit -m "Session 2: toolbelt baseline"
```
> ✅ **You should see:** `toolbelt-baseline.txt` written and committed — a dated record of what you had, version numbers included.

Update `PROGRESS.md`: Session 02 → **Done**.

---

## What "done" looks like
Every tool in the ten-phase plan launches on command. No future session stalls on "command not found."
