# Week 11 · Mystery box: Notes

> Your space is **My capture** below. Claude never touches it. Send your `my-findings.md` and it can be reviewed like a real report.

## My capture
<!-- Flags found, hints used, time taken, the one that fooled you, and what you would do first next time. -->

---

## Running reference (commands and gotchas)
| Command | What it does | Watch out |
| --- | --- | --- |
| `bash labs/mystery-up.sh` | Starts the box | Start the range first |
| `bash labs/mystery-up.sh fixed` | The version with the owner's changes | Scan the original **before** this |
| `bash labs/mystery-down.sh` | Removes the box | Do it before `range-down.sh` |
| `check_flags.py 'CR{...}'` | Checks flags by hash | Single quotes |
| `nmap -p- <target>` | All TCP ports | The default is only 1000 |
| `nmap -sU --top-ports 20 <target>` | The most common UDP ports | Silence means `open\|filtered` |
| `nc <target> <port>` | Connect and listen | Some services speak first |
| `curl -sI <url>` | Headers only | Tools often skip unusual headers |

## Takeaways
- **Tools find doors. People find problems.**
- **TCP is half of the picture.**
- **Know what your tool does not check**, and check that by hand.
- **Hidden is not fixed.** Retest with your original evidence.
- **Write it down when you find it**, not at the end.
