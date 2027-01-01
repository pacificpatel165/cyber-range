# Week 2 · Build your attacker box — Run

> **No targets attacked.** You're building your Kali attacker container and confirming its toolbelt. ~30 min (plus a one-time image build that pulls Kali + tools — let it run in the background).

---

## Contents

- [Part A — build and enter the attacker box (~15 min)](#part-a--build-and-enter-the-attacker-box-15-min)
  - [A1. Build + start it (~10 min, mostly waiting)](#a1-build--start-it-10-min-mostly-waiting)
  - [A2. Drop into it (~5 min)](#a2-drop-into-it-5-min)
- [Part B — confirm the toolbelt (inside the box) (~10 min)](#part-b--confirm-the-toolbelt-inside-the-box-10-min)
  - [B1. Run the checker — inside the container](#b1-run-the-checker--inside-the-container)
  - [B2. If something IS missing — fix the image, not the container](#b2-if-something-is-missing--fix-the-image-not-the-container)
- [Part C — record the baseline (~5 min)](#part-c--record-the-baseline-5-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 25 seconds), then type it yourself**

![Terminal replay. Week 2: into the box and back](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A — build and enter the attacker box (~15 min)

### A1. Build + start it (~10 min, mostly waiting)
The attacker is defined in `labs/attacker/Dockerfile` and wired into the compose as the `attacker` service. Build and start the whole range:

```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range/labs
bash range-up.sh        # builds cr-attacker on first run, then starts everything
```
> ✅ **You should see:** Docker building the `cyber-range/attacker` image (first time only — a few minutes), then `cr-attacker`, `cr-dvwa`, `cr-juice` all started. If the build is slow, that's the one-time tool download; later starts are instant.

### A2. Drop into it (~5 min)
```bash
bash attack.sh          # == docker exec -it cr-attacker bash
```
> ✅ **You should see:** a root shell *inside Kali* — your prompt changes to something like `root@attacker:/work#`. `/work` is your Cyber-Range repo, mounted in. Type `exit` to leave the box any time (it keeps running).

---

## Part B — confirm the toolbelt (inside the box) (~10 min)

### B1. Run the checker — inside the container
From the `root@attacker:/work#` shell:

```bash
bash phase-0-range-setup/week-02-toolbelt-check/check-toolbelt.sh
```
> ✅ **You should see:** every tool marked `OK <version>` and `Missing: 0`. Because the toolbelt is baked into the image, nothing should be missing — if something is, it belongs in the `Dockerfile`, not an ad-hoc `apt install` (that's the whole point of a reproducible box).

### B2. If something IS missing — fix the image, not the container
Don't `apt install` inside the running container (it vanishes on rebuild). Instead add the package to `labs/attacker/Dockerfile`, then rebuild:
```bash
# back on the HOST (exit the container first)
cd ~/MyWorkSpace/AI_Projects/Cyber-Range/labs
docker compose -f docker-compose.range.yml up -d --build attacker
```
> ✅ **You should see:** the image rebuild and `cr-attacker` recreated with the new tool. Re-run the checker — it should flip to `OK`.

---

## Part C — record the baseline (~5 min)

Inside the box, save a dated record of your toolbelt versions into the repo (it's mounted, so it persists):

```bash
# inside cr-attacker, at /work
bash phase-0-range-setup/week-02-toolbelt-check/check-toolbelt.sh \
  | tee phase-0-range-setup/week-02-toolbelt-check/toolbelt-baseline.txt
exit
```
Then on the host, commit it:
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
git add phase-0-range-setup/week-02-toolbelt-check/toolbelt-baseline.txt
git commit -m "Week 2: attacker-box toolbelt baseline"
```
> ✅ **You should see:** `toolbelt-baseline.txt` written and committed. Update `PROGRESS.md`: Week 02 → **Done**.

> **No copy needed — the mount does it.** `/work` inside the container *is* your WSL repo (bind-mounted via `..:/work` in the compose). So when you `tee` the file to `/work/phase-0-range-setup/...` from inside Kali, it lands straight in `~/MyWorkSpace/AI_Projects/Cyber-Range/...` on your Ubuntu host — same file, same instant. You don't `docker cp` and you don't cat/paste. You then `git add`/`commit` it **from the host**. (If a file ever *weren't* on the mount, `docker cp cr-attacker:/path ./` copies it out — but here you never need that.)

---

> **GUI tools, later (noted for when you need them).** Burp Suite (Phase 3) and the Wireshark GUI (Phases 1/6) need a display, so they're deliberately *not* in the CLI container. Two ways to add them when the time comes — we'll wire up whichever you prefer then:
> - **WSLg** — WSL2's built-in GUI support can display a container's Burp on your Windows desktop via an `-e DISPLAY` + X11 socket mount. Cleanest "everything in the box" option, a little setup.
> - **Simpler** — run Burp Suite Community (and Wireshark) natively on the host / Windows, pointed at the same `127.0.0.1:8080/3000`. Zero container changes.
>
> This is parked in `PROGRESS.md` → Revisit later, to be done at the start of Phase 3.

---

## What "done" looks like
You have a reproducible Kali attacker box you enter with one command, every tool confirmed present inside it, and your Ubuntu host left clean. From here on, "attack from Kali" means `bash attack.sh`.
