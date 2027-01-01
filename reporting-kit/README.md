# Reporting kit

Phase 9 deliverable: what you need to write up a finding and tell the right person.

| File | Use it for |
| --- | --- |
| [report-template.md](report-template.md) | A whole report |
| [finding-template.md](finding-template.md) | One finding, one page |
| [disclosure-mail.md](disclosure-mail.md) | Telling an owner privately |
| `cvss.py` | A CVSS 3.1 score with each letter explained |
| `test_cvss.py` | Offline tests |

```bash
python3 reporting-kit/cvss.py AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
python3 reporting-kit/test_cvss.py
```

The lessons and exercises are in [Phase 9](../phase-9-reporting-and-disclosure/concepts.md). Reports about other people's systems do not belong in this public repo.
