# Week 12 · Your own footprint: Run (the mission)

> **Scope:** you, and repos you own.
> **Window:** your normal Ubuntu window (user `pingp`), in the repo folder. No range needed.

---

## Contents

- [Part A: make a private place (~2 min)](#part-a-make-a-private-place-2-min)
- [Part B: what your repos say (~10 min)](#part-b-what-your-repos-say-10-min)
  - [B1. Look by hand first](#b1-look-by-hand-first)
  - [B2. Check all your repos](#b2-check-all-your-repos)
- [Part C: fix the future (~6 min)](#part-c-fix-the-future-6-min)
  - [C1. On GitHub](#c1-on-github)
  - [C2. In Git](#c2-in-git)
  - [C3. What about the old commits?](#c3-what-about-the-old-commits)
- [Part D: search for yourself (~15 min)](#part-d-search-for-yourself-15-min)
- [Part E: decide and act (~8 min)](#part-e-decide-and-act-8-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 25 seconds), then type it yourself**

![Terminal replay. Week 12: what a repo says about you](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A: make a private place (~2 min)
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
mkdir -p osint-defense/private
git check-ignore osint-defense/private/test
```
> ✅ **You should see** the path printed back. That means Git ignores it. **No output? Stop**, and run `bash sync-from-windows.sh` first. Your results must never reach GitHub.

---

## Part B: what your repos say (~10 min)

### B1. Look by hand first
```bash
git log -1 --format='%an <%ae>'
git log --format='%ae' | sort | uniq -c
```
- `%an` is the author's name, `%ae` the author's email address.
- `sort | uniq -c` groups equal lines and counts them.

> ✅ **You should see** every address that ever made a commit here. This repo is **public**, so everybody in the world can run these two commands.

### B2. Check all your repos
```bash
for r in ~/MyWorkSpace/AI_Projects/*/; do
  [ -d "$r/.git" ] && python3 osint-defense/repo_leaks.py "$r"
done
```
> ✅ **You should see** something like `commit email   so***@...   on 27 commits` for a repo. Values are masked, so you can share the output.

The tool reads the **whole history**, not just today's files: every line that was ever added. It looks for email addresses, Indian phone numbers, keys, `.env` files, and a `login in link`, which is a password inside an address such as `postgresql://name:password@server`. For that last one, open the line: an invented example is fine, a real password must be changed.

> ⚠️ **If it finds a key or a token:** change that key **now**, at the provider. Deleting the file does not help, because the history keeps it.

---

## Part C: fix the future (~6 min)

### C1. On GitHub
Open [Settings, Emails](https://github.com/settings/emails) and switch on both:
1. **Keep my email addresses private**
2. **Block command line pushes that expose my email**

The page also shows your private address. It looks like `12345+name@users.noreply.github.com`.

### C2. In Git
```bash
git config --global user.email "<your private address from that page>"
git var GIT_AUTHOR_IDENT
```
- `--global` sets it for every repo on this machine.
- `git var GIT_AUTHOR_IDENT` shows the name and address the **next** commit will carry.

> ✅ **You should see** the `noreply` address. An older repo can have its own setting that wins. Check with `git config --local user.email` inside it.

### C3. What about the old commits?

| Choice | Good | Bad |
| --- | --- | --- |
| **Leave them** | nothing breaks | the address stays readable |
| **Rewrite history** | new visitors do not see it | every commit number changes, links and clones break, and old copies may still exist |

For an **email address**, leaving it is a fair choice: the harm is mostly spam. For a **key**, rewriting is not enough anyway. Change the key. Write your decision and the reason in your notes.

---

## Part D: search for yourself (~15 min)
Use a **private browser window**, so that you see what a stranger sees. Write the results in `osint-defense/private/footprint.md`.
```bash
cp phase-2-osint-and-social-engineering/week-12-own-footprint/footprint-template.md osint-defense/private/footprint.md
```

| # | Search for | Why |
| --- | --- | --- |
| 1 | `"Your Full Name" city` | the first thing a stranger tries. Quotes mean "exactly this" |
| 2 | `"your.address@..."` | forums, old posts, leaked lists |
| 3 | `"your phone number"` | adverts, groups, documents |
| 4 | your usual username | links accounts that you thought were separate |
| 5 | `"Your Full Name" filetype:pdf` | résumés, event lists, college lists |
| 6 | your profile photo, in an image search | the same photo joins accounts together |
| 7 | your own address at [Have I Been Pwned](https://haveibeenpwned.com) | known data leaks |

> ✅ **You should have** one line for each search, even if it says "nothing". Then open your own public profiles in the private window and read them as a stranger.

---

## Part E: decide and act (~8 min)
For every line choose **keep**, **hide** or **remove**. Do the two most important ones **today**.

> 🎉 **The win:** your next commit no longer shows your address, and you can prove it with one command.

---

## What "done" looks like
You know what a stranger can learn about you, you changed the settings that leak, and every public fact is there because **you** chose it.
