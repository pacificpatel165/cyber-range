# Week 10 · Recon toolkit: Deep dive (optional)

_How and why the tool is built this way. About 15 minutes, with `recon.py` open beside it._

## One run is one data structure
Everything lands in one dictionary, and the report and the diff only **read** it. Scanning and thinking are separate.

```
run
├─ target, ip, started, wordlist
├─ ports     [ {port, service, version, confirmed, speaks_http} ]
├─ web       { "80": {status, headers we care about, cookie names} }
├─ content   { "80": {filter, why, paths: [ {path, status, size, listing} ]} }
└─ stages    { "ports": "ok", "content:80": "failed: ffuf did not finish" }
```
Because of that, you can write a new rule tomorrow and apply it to a scan from last month.

## Why `stages` exists
Many scripts do `except: pass` and carry on. The result looks clean and is wrong. Here every step ends as `ok` or `failed: reason`, and three places respect it: the report's top section, the diff's `?` lines, and the exit code (`1` if anything failed, so a scheduled job can notice).

**Try it.** In Kali, ask for a word list that does not exist, then compare:
```bash
python3 recon-toolkit/recon.py scan cr-dvwa --wordlist /nope.txt; echo "exit code: $?"
python3 recon-toolkit/recon.py diff cr-dvwa
```
> ✅ **You should see** `content:80 FAILED`, exit code 1, and a `?` line in the diff. The old paths are **not** reported as gone.

## How each defence maps to a known weakness

| In the code | Stops | CWE (Common Weakness Enumeration) |
| --- | --- | --- |
| `subprocess.run([...])` with a list | command injection | [CWE-78](https://cwe.mitre.org/data/definitions/78.html) |
| scan the checked address, not the name | time of check to time of use | [CWE-367](https://cwe.mitre.org/data/definitions/367.html) |
| `safe()` before text enters the report | script injection into your own report | [CWE-79](https://cwe.mitre.org/data/definitions/79.html) |
| cookie names only | secrets in saved files | [CWE-532](https://cwe.mitre.org/data/definitions/532.html) |
| timeouts on every call | a target that never answers | [CWE-400](https://cwe.mitre.org/data/definitions/400.html) |

A security tool reads hostile input all day, so it needs the same care as the apps it tests.

## The fix, one level deeper
`a2dismod autoindex` removes the feature for the whole server. The other common fix is `Options -Indexes` for one folder. Both hide the **list**. Neither protects the **files**: anyone who guesses `/config/config.inc.php.bak` still gets it. The full fix is to keep such files out of the web root.

## Where AI fits, and where it does not
- **Good use:** give a model the JSON and ask for a summary for a manager, or for questions a reviewer would ask.
- **Bad use:** let a model decide what to scan. The scope guard stays in code, where text cannot talk it out of a rule. AI Week 2 showed why: a prompt warning still failed 6 times out of 10, and the check in code failed 0 times.
- **Remember:** the JSON contains text from the target. If you paste it into a model, that text can carry instructions.

## Go further
- Run it every night with `cron` and save only the diff. You then have a small attack surface monitor.
- Read [how nmap decides a service name](https://nmap.org/book/vscan.html), and compare with `confirmed` in `parse_nmap`.
- Add HTTPS: `http.client.HTTPSConnection`. Think about what to do with a self-signed certificate before you switch checking off.
