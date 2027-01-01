# OSINT defence kit

OSINT (Open Source Intelligence) means learning from public information. This kit turns it around: **what do we give away, and how do we stop?** It is the Phase 2 deliverable.

| Tool | Question it answers | Week |
| --- | --- | --- |
| `repo_leaks.py` | What do my Git repos tell strangers? | [12](../phase-2-osint-and-social-engineering/week-12-own-footprint/01-brief.md) |
| `metadata_gate.py` | What is hidden inside this photo or document? | [13](../phase-2-osint-and-social-engineering/week-13-hidden-data/01-brief.md) |
| `mail_check.py` | Can a stranger send mail in this domain's name? | [14](../phase-2-osint-and-social-engineering/week-14-mail-domain-defence/01-brief.md) |
| `phish_triage.py` | Is this mail likely to be a trap? | [15](../phase-2-osint-and-social-engineering/week-15-phishing-triage/01-brief.md) |
| `one-page-policy.md` | What do we do from now on? | [16](../phase-2-osint-and-social-engineering/week-16-paper-trail/01-brief.md) |

```bash
python3 osint-defense/test_osint.py      # offline tests
```

**Rules.** Audit yourself, your own repos and your own company with permission. Never build a profile of another person. Your own results go in `osint-defense/private/`, which Git ignores.

**Limits.** The tools look for known patterns and fields. "Nothing found" is not proof. None of them opens a link, sends a mail or changes your originals.
