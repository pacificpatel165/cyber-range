# Week 1 · Scope & rules of engagement — Run

> **No targets this week.** You're bootstrapping the repo and writing the rules that keep every later week legal. ~30–40 min, all keyboard.

---

## Contents

- [Part A — make the repo real (~15 min)](#part-a--make-the-repo-real-15-min)
  - [A1. Sync the staging content into WSL (~5 min)](#a1-sync-the-staging-content-into-wsl-5-min)
  - [A2. Initialise git and make the first commit (~5 min)](#a2-initialise-git-and-make-the-first-commit-5-min)
  - [A3. Create the private GitHub repo and push (~5 min)](#a3-create-the-private-github-repo-and-push-5-min)
- [Part B — write your Rules of Engagement (~15 min)](#part-b--write-your-rules-of-engagement-15-min)
  - [B1. Fill in the ROE (~10 min)](#b1-fill-in-the-roe-10-min)
  - [B2. The scope-guard habit (~5 min)](#b2-the-scope-guard-habit-5-min)
- [Part C — lock it in (~5 min)](#part-c--lock-it-in-5-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 20 seconds), then type it yourself**

![Terminal replay. Week 1: write the rules, save them](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A — make the repo real (~15 min)

You create the GitHub repo and do the check-ins (Claude only writes content into the staging folder). Do it now so Phase 0 has a home.

### A1. Sync the staging content into WSL (~5 min)
Claude has written the whole `Cyber-Range` scaffold to `C:\MyWorkSpace\AI-Projects\Cyber-Range`. Pull it into WSL the same way you do for cyber-forge:

```bash
# from WSL Ubuntu
mkdir -p ~/MyWorkSpace/AI_Projects/Cyber-Range
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
# one-time: copy the sync helper out of the staging tree, then run it
cp /mnt/c/MyWorkSpace/AI-Projects/Cyber-Range/sync-from-windows.sh .
bash sync-from-windows.sh
```
> ✅ **You should see:** rsync listing the files (`README.md`, `templates/`, `phase-0-range-setup/…`) landing in your WSL repo.

### A2. Initialise git and make the first commit (~5 min)
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
git init
git add .
git status            # confirm proof/ and secrets are ignored, .sh files present
git commit -m "Scaffold Cyber-Range: Phase 0 range setup"
```
> ✅ **You should see:** a clean commit. `git status` should NOT list anything under `proof/` (the `.gitignore` excludes it).

### A3. Create the private GitHub repo and push (~5 min)
Create a **private** repo named `cyber-range` on GitHub (web UI or `gh repo create`), then:

> **Casing note:** the local folder is `Cyber-Range` (TitleCase, matching `Cyber-Forge` and `NetMind-AI`), but the GitHub repo is lowercase `cyber-range` — the same split you use for `Cyber-Forge` → `cyber-forge`. GitHub prefers lowercase repo names; the folder casing is yours.

```bash
git branch -M main
git remote add origin git@github.com:pacificpatel165/cyber-range.git
git push -u origin main
```
> ✅ **You should see:** the repo live on GitHub, private, default branch `main` — a sibling to `cyber-forge`.

---

## Part B — write your Rules of Engagement (~15 min)

### B1. Fill in the ROE (~10 min)
Open `roe.md` in this folder. It's a filled-in starting version — **read every line and adjust** the "Authorised platforms" and "Never" lists to match reality for you. This is the document you'd point to if anyone ever asked "why were you running Nmap?"

> ✅ **You should see:** an ROE that lists exactly the targets you'll use in this range and nothing else.

### B2. The scope-guard habit (~5 min)
Every `02-run.md` in this repo opens with a one-line **Scope guard** naming the target. Before you run *anything*, you read it and ask: *is this target on my ROE allow-list?* If it's not on the list, it's out of scope — full stop.

Prove the habit with a dry run — list what's actually listening on your machine so you know your own baseline:

```bash
# your OWN host only — this is you looking at you
ss -tlnp 2>/dev/null | head
```
> ✅ **You should see:** your local listening ports. This is the *only* kind of "scan your own box" that needs no further permission — it's yours.

---

## Part C — lock it in (~5 min)

```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
# after editing roe.md
git add phase-0-range-setup/week-01-scope-and-rules/roe.md
git commit -m "Week 1: my rules of engagement"
```
Update `PROGRESS.md`: set Week 01 to **Done**.

> ✅ **You should see:** ROE committed. Week 1 done.

---

## What "done" looks like
The `Cyber-Range` repo is live and private, and you have a written scope you can cite for every action in it. You never run a tool in this range without a target that's on that list.
