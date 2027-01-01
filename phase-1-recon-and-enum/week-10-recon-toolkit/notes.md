# Week 10 · Recon toolkit: Notes

> Your space is **My capture** below. Claude never touches it. Send your run output and it can be formatted into a findings block here.

## My capture
<!-- Your diff output, one thing the tool missed or you missed, your own rule, and what you would fix first. -->

---

## Running reference (commands and gotchas)
| Command | What it does | Watch out |
| --- | --- | --- |
| `recon.py check` | Are the tools and word list here? | Run it inside `cr-attacker`, not in WSL |
| `recon.py scan cr-dvwa cr-juice` | Full pipeline, saves JSON and Markdown | One name outside `scope.txt` stops everything |
| `recon.py diff cr-dvwa` | Compares the last two runs | `?` = unknown. `- port` first, then trust `- finding` |
| `recon.py report <run.json>` | Rebuilds the report from saved data | Use it to try a new rule without scanning |
| `a2dismod -f autoindex` | Apache stops listing folders | Files are still reachable by name. Undo: `a2enmod autoindex` |
| `apache2ctl configtest` | Checks settings before a reload | Do it every time |
| `who_scanned.py` | Finds a scan in an Apache log | Slow scans pass under the limit |
| `sudo chown -R "$USER" loot` | Makes `loot/` yours again | Kali runs as root, so new files belong to root |

## Takeaways
- **Failed is not empty.** Say "unknown" when you do not know.
- **A diff is worth more than a scan.** Change is the news.
- **Put the scope limit in code.**
- **Text from the target is untrusted**, even in your own report.
- **Gone is not fixed** until you know the port is still open.
