# Week 15 · Phishing triage: Notes

> Your space is **My capture** below. Claude never touches it. Keep real mails in `osint-defense/private/`, not here.

## My capture
<!-- Your six decisions, where you and the tool disagreed, and your one sentence for the phone. -->

---

## Running reference (commands and gotchas)
| Command | What it does | Watch out |
| --- | --- | --- |
| `phish_triage.py <mail.eml>` | Lists warning signs | Opens no link. No sign is not proof |
| `--trusted <domain>` | Finds names that look like it | Without it, look-alikes are missed |
| `--my-server <name>` | Believes only your server's result | Without it, a forged line can win |
| `less <mail.eml>` | Reads a mail as text | Safe. Nothing is loaded |

## Takeaways
- **Read a domain from the right, letter by letter.**
- **A pass says who sent it, not that it is honest.**
- **Money, account, password, code: call back on the number you have.**
- **Report fast. Nobody is blamed.**
