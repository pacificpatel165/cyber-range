# Week 12 · Your own footprint: Notes

> Your space is **My capture** below. Claude never touches it. **This file is public.** Write what you learned here, and keep the results in `osint-defense/private/`.

## My capture
<!-- What surprised you, what you changed, and your decision about old commits. No personal details. -->

---

## Running reference (commands and gotchas)
| Command | What it does | Watch out |
| --- | --- | --- |
| `git log --format='%ae' \| sort \| uniq -c` | Addresses in the history | Everybody can run it on a public repo |
| `repo_leaks.py <repo>` | Searches the whole history | Patterns only. A plain password is not found |
| `git var GIT_AUTHOR_IDENT` | The identity of the next commit | A local setting wins over the global one |
| `git check-ignore <path>` | Is this path ignored? | No output means **not** ignored |

## Takeaways
- **You decide what is public.** Not the default settings.
- **A leaked key is changed, not deleted.**
- **Combinations tell more than single facts.**
- **Only audit yourself.**
