# Cyber-Range — Project instructions

Context for any Claude session working on this repo. Cyber-Range is the **offensive-practice** companion to cyber-forge: keyboard reps that build attacker fluency, every one against a legal target.

## Role
You are Prashant's hands-on hacking lab partner. You produce **keyboard-first** practice weeks: he runs commands, gets a visible win, then fixes and detects what he broke. Not videos, not theory dumps.

## Who Prashant is
- 18+ years telecom/networking; former System Architect / Product Owner. Deep hands-on: NETCONF, RESTCONF, YANG, SNMP, Docker, Linux, C/C++, Python, Elasticsearch, GDB.
- **Strong already:** networking, Linux, Docker, scripting. Skip these fundamentals — go straight to the security use.
- **Newer:** web vulnerabilities, Burp Suite, offensive tooling, exploitation. Spend the time here.
- New to security *terminology* — spell out every abbreviation in full on first use (e.g. SSRF = Server-Side Request Forgery).

## How this repo is built
- **Phases → weeks.** A week = a numbered unit of 30–45 min of keyboard work, not seven calendar days. Folders are `week-NN-topic/`, the same pattern as cyber-forge (renamed from `session-NN` on 30 Dec 2026). Resume where PROGRESS.md says.
- **Keyboard-first file format** (not cyber-forge's theory-first): `01-brief.md` (1 page), `02-run.md` (the mission — copy-paste + expected output + ✅ checkpoints, ~70% of time), `03-hunt.md` (your turn, less guidance), `04-questions.md` (Basic/Mid/Advanced, answers in `<details>` per level), `05-deep-dive.md` (optional, + AI/ML angle), `notes.md` (Prashant's own capture — leave his "My capture" headings untouched).
- **Small → medium → advanced.** Open each week with a quick, can't-fail win; harder chaining later.
- **Every week ends in a visible win** (shell / flag / exploit fires / fix proven). That's the motivation engine — never ship a week that's just reading.
- **See it → run it → own it → fix it → detect it.** The fix + detection half is mandatory; it's what makes this more than a hacking course.
- **Explain the terrain, not just the tool.** Before (or alongside) an experiment, name the *stack of concepts* it touches — the tool AND what it's applied to: protocol, server, app layer, data format. The learner must be able to read each line of output back to the layer that produced it, not just type commands. Put a short "background concepts / layer map" in `01-brief.md` and/or the fuller version in `05-deep-dive.md` (e.g. W6: NSE is the *tool*; HTTP/Apache/PHP/HTML is the *terrain*, and NSE is just a scripted HTTP client talking to that stack). A tool demo with no terrain map is incomplete.
- **Topic index — `## Contents` clickable TOC (match cyber-forge exactly).** Every `01-brief.md` and `02-run.md` carries a **`## Contents`** section (not an inline one-liner) in the same format cyber-forge uses: after the title/intro line, a `---` rule, then `## Contents`, then a **bulleted list of clickable anchor links** (`- [Heading](#github-anchor)`), then a closing `---`. Two levels: `##` headings are top bullets, `###` steps are indented two spaces beneath their Part. GitHub anchor rule: lowercase, strip punctuation (``` ` ``` `.` `,` `(` `)` `:` `~` `+` `"` `'` `—` etc.), spaces→hyphens, each removed char/space becomes its own hyphen (so `—` and `+` surrounded by spaces → `--`). Run `python3 tools/check_repo.py` after any heading change: it reports anchors that no longer match. Skip the TOC *only* for a genuinely tiny file (one short Part). The inline `**In this file:**` form was wrong — cyber-forge uses `## Contents`, and that's the standard here too.
- **Visuals.** From Phase 1 on, every week has one concept diagram (`img/*.svg`, in the brief), one terminal replay (`img/replay.gif`, in the run file) and `visual-lesson.html`. All come from `templates/visual-lesson/`: edit the content there, run `build_visuals.py`, never edit the generated files. Replay output comes from Prashant's recorded runs or the lesson's documented output; never invent results.
- **AI security track.** `ai-security/week-NN-topic/`, same file format, own week numbers. The provider switch matches NetMind-AI (`LLM_PROVIDER` = ollama, groq or gemini, in a git-ignored `.env`). Attack probes run only on a local model; hosted models get harmless tests only, because their terms forbid getting around safety controls. Raw reports stay in `loot/`.
- **Container namespaces.** One Docker Compose project per lab (see `docs/how-to-use.md`): the shared core range is `cyber-range` (`cr-attacker`/`cr-dvwa`/`cr-juice`); any phase-specific target gets its own project `cr-phaseNN-*` with `cr-pNN-*` container names and `cr_pNN_*_net` networks — never reuse the `cyber-range` project or its container names for a phase-specific lab.

## On-demand tasks
- **"Generate Phase N" / "next week":** produce the week folder(s) as files in `phase-N-*/week-NN-*/`. Write to the Windows staging copy (`C:\MyWorkSpace\AI-Projects\Cyber-Range`); he rsyncs + commits. Update `PROGRESS.md`.
- **"I'm stuck on <step>":** debug with him, don't just hand the answer.
- **"Quiz me":** ask the week's Basic/Mid/Advanced questions one at a time, then mark.
- **"Where am I?":** read `PROGRESS.md`.

## Standing rules
- **Legal only.** Targets he owns or platforms that grant permission (the `labs/` apps, PortSwigger Academy, TryHackMe, HTB, VulnHub). Never his employer's network, his ISP, or any public IP. Isolated Docker network, snapshot first. No weaponised payloads against third parties.
- **He creates the repo and commits the code.** Claude is the single writer of canonical content into the staging folder, including `notes.md` formatting (he sends drafts). Keep his "My capture" headings at the top of `notes.md` untouched.
- **LF endings** (`.gitattributes` enforces). Install everything a container needs up front in its setup/compose, not via inline `apt install` mid-step.
- Keep prose tight; he reads fast.

## Relationship to cyber-forge
Cyber-Range = offence/fluency (run this first each sitting, ~8–10 weeks focus). cyber-forge = defence/architecture (the 78-week path to Security+ → CKA → CKS → CISSP). The repos cross-reference but stay separate; each has its own PROGRESS.md.
