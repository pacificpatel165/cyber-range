# Session 6 · Nmap Scripting Engine — Notes

> Your space. Claude never touches anything under **My capture**.

## My capture
<!-- Your own notes, pastes, the script output / request you caught. -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `-sC` | run default scripts (`= --script=default`) | almost all `safe`; the extra indented lines under the port are the findings |
| `-sV -sC` | version detection + default scripts | one run, two jobs; good first pass on any open port |
| `--script-help <name>` | describe a script **without running it** | always do this first — it prints the **categories** (your safety check) |
| `--script <a>,<b>` | run named scripts | comma-separated, no spaces |
| `--script "http-* and safe"` | category/boolean selection | **quote it** — `and`/`*` are NSE expression syntax, not shell |
| `--script-args http.useragent='…'` | change the request user-agent | hides the "Nmap" name, not the behaviour (burst + odd paths still show) |
| `/usr/share/nmap/scripts/` | the `.nse` script files on disk | `--script-updatedb` rebuilds `script.db` after adding scripts |
| `-oX <file>` | structured XML output | put under `/work/loot/` (git-ignored); parse later, feed automation (S10) |

## Takeaways
- **NSE = interrogation, not scanning.** A port scan says *open*; a script says *what it is*. Each finding is one script's answer to one real request.
- **NSE completes the handshake** (like `-sT`), because it must speak the protocol — that's why it's powerful **and** loud (the request reaches the app and is logged).
- **Category = blast-radius, not read-vs-write.** `http-enum` only reads but is `intrusive` (big abnormal burst). Authorisation (your ROE) + category (nmap's blast-radius hint) decide what you run.
- **Finding ↔ request is one-to-one.** 10 paths found ≈ 10 requests the server logged. The attacker's intel is the defender's detection signal — same event, two viewpoints.
- **Defender's tells:** `Nmap Scripting Engine` user-agent, request rate from one source, spray of 404s to scanner-known paths. Fix on the target: `ServerTokens Prod`, drop `X-Powered-By`, add security headers.
