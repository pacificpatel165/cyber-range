# Week 14 · Mail in your name: Notes

> Your space is **My capture** below. Claude never touches it.

## My capture
<!-- The results of your own domain or example.com, and one thing you saw in a real mail header. No private addresses. -->

---

## Running reference (commands and gotchas)
| Command | What it does | Watch out |
| --- | --- | --- |
| `dig +short TXT <domain>` | SPF and other text records | No output can also mean that the question failed |
| `dig +short TXT _dmarc.<domain>` | The DMARC record | The underscore name is easy to forget |
| `mail_check.py <domain>` | Reads and judges all three | DKIM needs a real mail |
| `mail_check.py <domain> --zone <file>` | The same from a text file | For planning a change before you make it |

## Takeaways
- **Only DMARC looks at the address people see.**
- **p=none watches. p=reject protects.**
- **One SPF record, and not more than 10 lookups.**
- **Your name is safe. The reader is not**, until Week 15.
