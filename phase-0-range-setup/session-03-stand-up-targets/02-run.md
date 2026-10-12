# Session 3 · Stand up the practice targets — Run

> **Scope:** DVWA + Juice Shop on your own host, bound to `127.0.0.1`. Both yours.
> ~35–45 min. The compose file and helper scripts live in `labs/`.

## Part A — the quick win: both targets up (~10 min)

### A1. Start them (~5 min)
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range/labs
bash range-up.sh
```
> ✅ **You should see:** Docker pulling the two images (first time only), then:
> ```
> DVWA        http://127.0.0.1:8080
> Juice Shop  http://127.0.0.1:3000
> ```

### A2. Open them in a browser (~5 min)
Visit both URLs.
> ✅ **You should see:** DVWA's login/setup page at `:8080`, and the Juice Shop storefront at `:3000`. If a page isn't ready yet, give it 20–30 s (Juice Shop takes a moment to boot) and refresh.

---

## Part B — prove it's caged (~10 min)

This is the step most people skip — and it's the one that keeps you safe. You'll confirm the targets are reachable from your host but **cannot** reach the internet.

### B1. Run the isolation check (~5 min)
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range/labs
bash range-check.sh
```
> ✅ **You should see:** both URLs return `HTTP 200` (reachable from host), and then:
> `OK: a container on range_net could NOT reach the internet. Isolation holds.`

### B2. Understand *why* (~5 min)
```bash
docker network ls | grep range          # list the networks compose created
docker network inspect labs_range_net | grep -i internal   # confirm internal: true
```
> ✅ **You should see:** `range_net` listed, and `"Internal": true` in the inspect output. That one flag is what removes the default route — the targets physically cannot send a packet to the internet. (If the network name differs, use what `docker network ls` shows.)

---

## Part C — make them usable (~15 min)

### C1. Initialise DVWA (~5 min)
1. Go to `http://127.0.0.1:8080` → log in with **admin / password**.
2. On the setup page, scroll down and click **Create / Reset Database**.
3. Log in again if prompted. Then go to **DVWA Security** and set the level to **Low** for now (you'll raise it later).

> ✅ **You should see:** the DVWA menu (Brute Force, Command Injection, SQL Injection, XSS, …). Each menu item is a vulnerability you'll attack in Phase 5.

### C2. Open the Juice Shop scoreboard (~5 min)
Juice Shop hides its scoreboard — finding it is literally the first challenge.
```
Hint: try visiting  http://127.0.0.1:3000/#/score-board
```
> ✅ **You should see:** a grid of challenges by difficulty, all unsolved. This is your Phase 5 target list — each solved challenge is a logged win.

### C3. Snapshot your starting state (~5 min)
```bash
# confirm both containers are healthy and note the image versions you're on
docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}' | grep cr-
```
> ✅ **You should see:** `cr-dvwa` and `cr-juice` both `Up`. Paste this into `notes.md` so you know which image versions your future findings were against.

### Tear down when done
```bash
bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-down.sh
```
> ✅ **You should see:** both containers stopped. `range-up.sh` brings them back any time — DVWA keeps its database between runs unless you remove the volume.

Update `PROGRESS.md`: Session 03 → **Done**, Win logged = Yes.

---

## What "done" looks like
Two commands (`range-up.sh` / `range-down.sh`) stand your whole web lab up and down, and you've *proved* it's isolated. Every web phase from here starts with `range-up.sh` and zero setup friction.
