# Session 7 · Service enumeration — Notes

> Your space. Claude never touches anything under **My capture**.

## My capture
<!-- Your own notes, the two target profiles, pastes. -->

### Profile: cr-dvwa
<!-- fill: ports / service / stack / methods / interesting / headers / evidence -->

### Profile: cr-juice
<!-- fill: ports / service / stack / methods / interesting / headers / evidence -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `nmap -p- <t>` | scan all 65535 ports | default is only top-1000; `-p-` so nothing hides on a high port |
| `nmap -sV -p <n> <t>` | probe + confirm service/version | **non-standard port shows a wrong guess (`3000`→`ppp`) until `-sV`** — this is the session's core habit |
| `shortport.http` (NSE portrule) | "run only on HTTP ports" | keys off the *current* service label → needs `-sV` on odd ports or http scripts **skip silently** |
| `whatweb http://<t>[:port]/` | fingerprint the tech stack | `-a 1` passive / `-a 3` aggressive (louder) |
| `nmap -sV --script http-title,http-headers,http-methods,http-enum` | targeted HTTP enumeration | always include `-sV` so the scripts fire on odd ports |
| `curl -I http://<t>/` | raw response headers (HEAD) | the ground truth — verify what the tools summarised |
| `curl -s http://<t>/robots.txt` | the owner's "don't index" list | often *hands* you the interesting/hidden paths |
| `-oA /work/loot/<name>` | save .nmap/.gnmap/.xml evidence | git-ignored; parse later (S10), don't re-scan |

## Takeaways
- **Scanning ≠ enumeration.** Scanning = "what ports are open"; enumeration = "what exactly is it + what does it expose." Findings come from enumeration.
- **`-sV` on every non-standard port**, always. A port is only "HTTP" to nmap (and to the HTTP scripts) once `-sV` proves it — otherwise you enumerate a service nmap doesn't know exists (the `3000`→`ppp` trap).
- **Layer the tools:** `-sV` (version) → `whatweb` (stack) → NSE (behaviour) → `curl` (ground truth). Agreement = confidence; disagreement = a finding.
- **Read the stack early:** Apache/PHP = find *files/paths*; Node/Express = find *routes/APIs* (and it advertises less). The architecture redirects your whole approach.
- **Enumeration is the loud phase:** `-p-` + `-sV` + HTTP burst from one IP is textbook-detectable. Thorough and loud are the same thing — tune `-T`/scope to the engagement.
- **Output is a profile, not scrollback:** ports / service / stack / methods / interesting / headers / evidence — the schema S10 will automate.
