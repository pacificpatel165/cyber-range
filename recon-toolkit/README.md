# Recon toolkit

One command that does Weeks 5 to 8: find the ports, name the services, profile the web server, discover its content, then write a report with evidence and fixes. A second command shows what changed since last time.

**Lab only.** It scans names in `scope.txt` that resolve to a private address, and refuses everything else. The lesson is [Week 10](../phase-1-recon-and-enum/week-10-recon-toolkit/01-brief.md).

```bash
bash labs/range-up.sh && bash labs/attack.sh        # then, inside cr-attacker:
python3 recon-toolkit/recon.py check
python3 recon-toolkit/recon.py scan cr-dvwa cr-juice
python3 recon-toolkit/recon.py diff cr-dvwa
```

| File | What it is |
| --- | --- |
| `recon.py` | The toolkit: `check`, `scan`, `report`, `diff`. Python standard library plus nmap and ffuf |
| `scope.txt` | The allow-list |
| `who_scanned.py` | The defender's half: finds a content scan in an Apache log |
| `test_recon.py` | 18 tests that need no range: `python3 recon-toolkit/test_recon.py` |
| `my_rules.py` | Optional and yours: your own findings (Week 10 hunt) |
| `sample-report/` | An example report |

Runs are saved in `loot/recon/<target>/` as JSON (JavaScript Object Notation) and Markdown. `loot/` is not committed.

**Limits.** Plain HTTP (HyperText Transfer Protocol) only, no HTTPS. TCP (Transmission Control Protocol) only, no UDP. No login, so it sees what a stranger sees. The rules are simple: "no finding" does not mean safe.
