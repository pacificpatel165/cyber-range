# Week 4 · Methodology map — Run

> **Scope:** your own DVWA, `127.0.0.1` only. Recon actions only. ~30 min.
> Start the targets first: `bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-up.sh`

---

## Contents

- [Part A — the quick win: name the phases (~10 min)](#part-a--the-quick-win-name-the-phases-10-min)
  - [A1. Fill in the mapping (~10 min)](#a1-fill-in-the-mapping-10-min)
- [Part B — make it concrete on a real target (~15 min)](#part-b--make-it-concrete-on-a-real-target-15-min)
  - [B1. Reconnaissance (~5 min)](#b1-reconnaissance-5-min)
  - [B2. Discovery (~5 min)](#b2-discovery-5-min)
  - [B3. Credential Access (~5 min)](#b3-credential-access-5-min)
- [Part C — lock in Phase 0 (~5 min)](#part-c--lock-in-phase-0-5-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 20 seconds), then type it yourself**

![Terminal replay. Week 4: one action, one name](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A — the quick win: name the phases (~10 min)

### A1. Fill in the mapping (~10 min)
Open `methodology-map.md` in this folder. It lists the ten Cyber-Range phases with a blank "ATT&CK tactic" column. Fill each row with the tactic(s) it serves, from this short list:

```
Reconnaissance · Resource Development · Initial Access · Execution ·
Persistence · Privilege Escalation · Defense Evasion · Credential Access ·
Discovery · Lateral Movement · Collection · Command and Control ·
Exfiltration · Impact
```
These are the 14 **Enterprise tactics** — click any of them in the live matrix to see its techniques: **[attack.mitre.org](https://attack.mitre.org/)** (or the matrix view at [attack.mitre.org/matrices/enterprise](https://attack.mitre.org/matrices/enterprise/)).
> ✅ **You should see:** every phase tagged with at least one tactic. (A filled reference is in the `<details>` at the bottom of that file — try it yourself first.)

---

## Part B — make it concrete on a real target (~15 min)

Do a tiny recon pass on your own DVWA and **label each action with its tactic**. This is the whole point — the map means nothing until you walk it.

### B1. Reconnaissance (~5 min)
```bash
# What's listening and what does it say about itself?
curl -sI http://127.0.0.1:8080/ | head
```
> ✅ **You should see:** the `Server: Apache/2.4.25 (Debian)` header, a `PHPSESSID` cookie, and `Location: login.php` (this image sends no `X-Powered-By` — the cookie and redirect are the tells). **Tactic: [Reconnaissance](https://attack.mitre.org/tactics/TA0043/)** — learning the target without touching anything sensitive.

### B2. Discovery (~5 min)
```bash
# What does the app link to? Follow the redirect (-L): http://127.0.0.1:8080/
# answers 302 with an EMPTY body, so the real page to read is login.php.
curl -sL http://127.0.0.1:8080/ | grep -oiE '(href|action|src)="[^"]+"' | sort -u | head
```
> ✅ **You should see:** a few links / form targets from the login page (e.g. `action="login.php"`, a stylesheet, a footer link). **Tactic: [Discovery](https://attack.mitre.org/tactics/TA0007/)** — mapping the attack surface from inside reach.
>
> **Why your plain `curl -s http://127.0.0.1:8080/ | grep href` came back empty:** a `302` redirect carries **no body**, and `curl` does **not** follow redirects unless you add **`-L`**. So you were grepping an empty response. `-L` makes curl follow to `login.php` and grep *that*. (Real content discovery — brute-forcing hidden paths with `ffuf`/`gobuster` — is Phase 1; this is just the taste.)

### B3. Credential Access (~5 min)
Open DVWA's **Brute Force** page in the browser and try the default login **`admin` / `password`**.
> ✅ **You should see:** `Welcome to the password protected area admin` and a success image — DVWA confirming the login worked. **You just performed Credential Access.**
>
> **About the "T1110" label, and that image:** `T1110` isn't printed on the page — it's the **MITRE ATT&CK technique ID** for *Brute Force* in the public catalog: [attack.mitre.org/techniques/T1110](https://attack.mitre.org/techniques/T1110/). The image is just DVWA's "you're in" graphic. One nuance to keep: logging in **once with a known default password** is really [**Valid Accounts — T1078**](https://attack.mitre.org/techniques/T1078/) (default-credential abuse); [**Brute Force — T1110**](https://attack.mitre.org/techniques/T1110/) is *trying many* passwords until one works — which you'll automate against this exact page with `hydra` in Phases 5/7. Same page, two techniques; label yours as the one you actually did (here: **T1078**).

Write these three labelled actions into `methodology-map.md` under "My first walk."

> ✅ **You should see:** three real actions on your target, each tagged with its ATT&CK tactic and (where you can) a technique ID.

---

## Part C — lock in Phase 0 (~5 min)

Single-writer rule (see `docs/how-to-use.md`): **send Claude your inputs**, Claude writes `methodology-map.md`, then you sync + commit. So:
1. Tell Claude your **A1 tactic answers** (your phase→tactic mapping) and your **Part B "first walk"** (the commands you ran + the tactic you'd label each).
2. Claude formats them into `methodology-map.md` and writes it to staging.
3. You pull + commit:
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
bash sync-from-windows.sh
git add phase-0-range-setup/week-04-methodology-map/methodology-map.md
git commit -m "Week 4: methodology map + first labelled recon walk"
```
Update `PROGRESS.md`: Week 04 → **Done**. **Phase 0 complete** — ask Claude to generate Phase 1.

> ✅ **You should see:** the map committed, Phase 0 fully Done in PROGRESS.md.

---

## What "done" looks like
You can name which phase of an intrusion any action belongs to, in ATT&CK's vocabulary. From here on, every week will tell you its tactic — and now you know what that means.
