# Week 3 · Stand up the practice targets — Run

> **Scope:** DVWA + Juice Shop on your own host, bound to `127.0.0.1`. Both yours.
> ~35–45 min. The compose file and helper scripts live in `labs/`.

---

## Contents

- [Part A — the quick win: both targets up (~10 min)](#part-a--the-quick-win-both-targets-up-10-min)
  - [A1. Start them (~5 min)](#a1-start-them-5-min)
  - [A2. Open them in a browser (~5 min)](#a2-open-them-in-a-browser-5-min)
- [Part B — prove it's private (~10 min)](#part-b--prove-its-private-10-min)
  - [B1. Run the safety check (~5 min)](#b1-run-the-safety-check-5-min)
  - [B2. Understand *why loopback, not `internal`* (~5 min)](#b2-understand-why-loopback-not-internal-5-min)
- [Part C — make them usable (~15 min)](#part-c--make-them-usable-15-min)
  - [C1. Initialise DVWA (~5 min)](#c1-initialise-dvwa-5-min)
  - [C2. Open the Juice Shop scoreboard (~5 min)](#c2-open-the-juice-shop-scoreboard-5-min)
  - [C3. Snapshot your starting state (~5 min)](#c3-snapshot-your-starting-state-5-min)
  - [Tear down when done](#tear-down-when-done)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 20 seconds), then type it yourself**

![Terminal replay. Week 3: start it, then prove it is private](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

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

## Part B — prove it's private (~10 min)

This is the step most people skip — and it's the one that keeps you safe. The guarantee that matters for a vulnerable app is: **only you can reach it.** You'll confirm it's reachable from your own machine and bound to loopback (`127.0.0.1`), so nothing on your LAN or your employer's network can touch it.

### B1. Run the safety check (~5 min)
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range/labs
bash range-check.sh
```
> ✅ **You should see:** DVWA return **`HTTP 302`** (an unauthenticated request to `/` redirects to `login.php` — normal, not an error) and Juice Shop **`HTTP 200`**; then `cr-dvwa` and `cr-juice` each report **`OK: bound to 127.0.0.1:... — loopback only`**; and the final line `Result: targets are private to this machine. Safe to attack.` A `0.0.0.0` binding anywhere is a red flag — it means the app is on your LAN. (Any of `200/301/302` means "reachable"; only `000` means it's not up.)

### B2. Understand *why loopback, not `internal`* (~5 min)
```bash
docker port cr-dvwa                       # host binding: expect 127.0.0.1:8080, NOT 0.0.0.0
docker network ls | grep range           # the network is named cr_range_net (not labs_range_net)
docker network inspect cr_range_net | grep -i internal   # expect "Internal": false
```
> ✅ **You should see:** DVWA bound to `127.0.0.1:8080`, and the network is a **normal bridge** (`"Internal": false`). Two things to hold onto:
> - **Why not `internal: true`?** An internal network blocks outbound traffic — but it *also* blocks the inbound published-port path, so the app becomes unreachable (`HTTP 000`). The privacy you want comes from the **`127.0.0.1` binding**, not from `internal`.
> - **The one accepted trade-off:** on a normal bridge the containers *can* reach the internet. For stock DVWA/Juice Shop images that's a minor risk. If you want true no-egress *and* host access, that needs a small reverse-proxy in front — see `05-deep-dive.md` (optional).

> **Windows browser note:** you run Docker in WSL2, but `http://127.0.0.1:8080` works in your Windows browser too — WSL2 forwards localhost to Windows automatically. If it ever doesn't, reach it from WSL first (`curl 127.0.0.1:8080`) to confirm the container is up.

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

Update `PROGRESS.md`: Week 03 → **Done**, Win logged = Yes.

---

## What "done" looks like
Two commands (`range-up.sh` / `range-down.sh`) stand your whole web lab up and down, and you've *proved* it's isolated. Every web phase from here starts with `range-up.sh` and zero setup friction.
