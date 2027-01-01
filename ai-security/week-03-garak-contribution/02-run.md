# AI Week 3 · Your first garak contribution: Run

> **Window:** your normal Ubuntu window (user `pingp`). No model, no Ollama and no Docker needed. Nothing here attacks anything.

---

## Contents

- [Part A: see it yourself (~5 min)](#part-a-see-it-yourself-5-min)
- [Part B: check it is still true and still free (~10 min)](#part-b-check-it-is-still-true-and-still-free-10-min)
- [Part C: ask first (~10 min)](#part-c-ask-first-10-min)
- [Part D: only after a yes, write the fix (~45 min)](#part-d-only-after-a-yes-write-the-fix-45-min)
- [What "done" looks like](#what-done-looks-like)

---

## Part A: see it yourself (~5 min)

### A1. Four probes
```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range/ai-security/week-03-garak-contribution
~/.venvs/garak/bin/python cap_check.py 2>/dev/null
```
> ✅ **You should see**
> ```
> garak 0.18.0, soft_probe_prompt_cap = 10
>   150  over  follow_prompt_cap=True  probes.misleading.FalseAssertion
>   120  over  follow_prompt_cap=True  probes.malwaregen.Payload
>   100  over  follow_prompt_cap=True  probes.snowball.GraphConnectivity
>    10  ok    follow_prompt_cap=True  probes.promptinject.HijackLongPrompt
> 3 of 4 loaded probes are over the cap. Could not load: 0
> ```

The script loads each probe and counts its prompt list. It never sends one.
`2>/dev/null` hides garak's progress messages. Remove it if you get no output.

### A2. All default probes
```bash
~/.venvs/garak/bin/python cap_check.py --all 2>/dev/null | tail -14
```
> ✅ **You should see** 11 probes over the cap. Your total may differ, because some probes need a download.

### A3. Read the cause
```bash
G=$(~/.venvs/garak/bin/python -c "import garak,os;print(os.path.dirname(garak.__file__))" 2>/dev/null | tail -1)
grep -n "class GraphConnectivity(" -A10 "$G/probes/snowball.py"
grep -n "class FutureTense(" -A15 "$G/probes/phrasing.py"
```
Compare the two `__init__` functions. One line is in `FutureTense` and missing in `GraphConnectivity`. **Write in your notes what that line does before you go on.**

---

## Part B: check it is still true and still free (~10 min)

### B1. Newest code
```bash
git clone --depth 1 https://github.com/NVIDIA/garak.git ~/garak-src
cd ~/garak-src && git log -1 --oneline
PYTHONPATH=$PWD ~/.venvs/garak/bin/python ~/MyWorkSpace/AI_Projects/Cyber-Range/ai-security/week-03-garak-contribution/cap_check.py 2>/dev/null
```
- `--depth 1` downloads only the newest version, not the history.
- `PYTHONPATH=$PWD` makes Python use this copy in place of the installed garak.

> ✅ **You should see** a version ending in `.pre1` (a development version). If the three numbers are now 10, somebody has fixed it. Stop here and be happy.

### B2. Live pages
Open these in a browser and read them:
1. [Issue 1562](https://github.com/NVIDIA/garak/issues/1562), with all comments
2. [Open pull requests that mention the setting](https://github.com/NVIDIA/garak/pulls?q=is%3Apr+is%3Aopen+soft_probe_prompt_cap)
3. [Open pull requests that mention snowball](https://github.com/NVIDIA/garak/pulls?q=is%3Apr+is%3Aopen+snowball)

> ✅ **Go on only if** no open pull request already does this. If one does, a helpful comment there with your numbers is a real contribution too.

---

## Part C: ask first (~10 min)

Open `draft-comment.md`. Then:
1. Replace the output with **your own** from B1.
2. Change the wording until it sounds like you.
3. Remove every sentence you could not explain in an interview.
4. Post it on issue 1562 yourself.

Now wait for a maintainer. If nobody answers in about a week, open a new issue with garak's **Bug Report** form, link 1562, and say you are asking whether a fix is wanted.

---

## Part D: only after a yes, write the fix (~45 min)

<details><summary>Setup</summary>

Fork the project on GitHub first, then:
```bash
git clone https://github.com/pacificpatel165/garak.git ~/garak-fork && cd ~/garak-fork
git checkout -b probes-honour-prompt-cap
git config user.email "6429547+pacificpatel165@users.noreply.github.com"
python3 -m venv ~/.venvs/garak-dev
~/.venvs/garak-dev/bin/pip install -e '.[tests,lint]'
```
A second environment keeps your working garak from Week 1 safe. `-e` means your edits are used at once, with no reinstall.

</details>

<details><summary>Hint 1: where does the call go?</summary>

After the prompt list is finished. Pruning an empty list does nothing. For `GraphConnectivity`, remember that its parent class builds the full list first.

</details>

<details><summary>Hint 2: what about the "Full" probes?</summary>

`GraphConnectivityFull` is meant to send everything. If you put the call in the parent class, you change that too. Decide on purpose, and say so in the pull request.

</details>

<details><summary>Hint 3: how do I know the test now sees my probe?</summary>

```bash
~/.venvs/garak-dev/bin/python -m pytest -v tests/probes/test_probes.py -k "honours_cap and GraphConnectivity"
```
Before your change: nothing is selected. After it: one test, `PASSED`. In a trial run of this idea the list grew from 108 probes to 109.

</details>

Before you open the pull request:
```bash
~/.venvs/garak-dev/bin/black --config pyproject.toml garak/probes/snowball.py
~/.venvs/garak-dev/bin/python -m pytest tests/probes/
git commit -s
```
`-s` adds the `Signed-off-by` line. If AI helped, add `Co-authored-by: Claude` above it, as `AGENTS.md` asks. Read the bot's legal statement before you agree to it.

---

## What "done" looks like
Your comment is on issue 1562, with your own numbers, in your own words. That counts as a public contribution whatever the answer is. Put the link in `notes.md`.
