# Session 4 · Methodology map — Run

> **Scope:** your own DVWA, `127.0.0.1` only. Recon actions only. ~30 min.
> Start the targets first: `bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-up.sh`

## Part A — the quick win: name the phases (~10 min)

### A1. Fill in the mapping (~10 min)
Open `methodology-map.md` in this folder. It lists the ten Cyber-Range phases with a blank "ATT&CK tactic" column. Fill each row with the tactic(s) it serves, from this short list:

```
Reconnaissance · Resource Development · Initial Access · Execution ·
Persistence · Privilege Escalation · Defense Evasion · Credential Access ·
Discovery · Lateral Movement · Collection · Command and Control ·
Exfiltration · Impact
```
> ✅ **You should see:** every phase tagged with at least one tactic. (A filled reference is in the `<details>` at the bottom of that file — try it yourself first.)

---

## Part B — make it concrete on a real target (~15 min)

Do a tiny recon pass on your own DVWA and **label each action with its tactic**. This is the whole point — the map means nothing until you walk it.

### B1. Reconnaissance (~5 min)
```bash
# What's listening and what does it say about itself?
curl -sI http://127.0.0.1:8080/ | head
```
> ✅ **You should see:** the `Server:`/`X-Powered-By:` headers. **Tactic: Reconnaissance** — you're learning the target without touching anything sensitive.

### B2. Discovery (~5 min)
```bash
# What pages/endpoints exist? (gentle, your own box)
curl -s http://127.0.0.1:8080/ | grep -oE 'href="[^"]+"' | sort -u | head
```
> ✅ **You should see:** a list of linked pages (login.php, setup.php, the vuln pages…). **Tactic: Discovery** — mapping the attack surface from inside reach.

### B3. Credential Access (concept only) (~5 min)
Look at DVWA's **Brute Force** page in the browser. Don't attack it yet — just identify it.
> ✅ **You should see:** a login form. **Tactic: Credential Access (T1110 Brute Force)** — this is what Phase 5/7 will actually exploit. You've now located it and named the technique.

Write these three labelled actions into `methodology-map.md` under "My first walk."

> ✅ **You should see:** three real actions on your target, each tagged with its ATT&CK tactic and (where you can) a technique ID.

---

## Part C — lock in Phase 0 (~5 min)

```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
git add phase-0-range-setup/session-04-methodology-map/methodology-map.md
git commit -m "Session 4: methodology map + first labelled recon walk"
```
Update `PROGRESS.md`: Session 04 → **Done**. **Phase 0 complete** — ask Claude to generate Phase 1.

> ✅ **You should see:** the map committed, Phase 0 fully Done in PROGRESS.md.

---

## What "done" looks like
You can name which phase of an intrusion any action belongs to, in ATT&CK's vocabulary. From here on, every session will tell you its tactic — and now you know what that means.
