# Week 12 · Your own footprint: Deep dive (optional)

## What a commit really contains
```bash
git cat-file -p HEAD
```
```
tree 3f1c...                                     the files
parent 9ab2...                                   the commit before
author    Name <address> 1767264068 +0530        who wrote it, when, and the time zone
committer Name <address> 1767264068 +0530        who stored it
```
- `git cat-file -p` prints an object from Git's store in readable form.
- The commit number is a **hash** of this text. Change one letter of the address, and the number changes. The next commit contains that number, so it changes as well, and so on. That is why rewriting breaks every later commit.
- The time zone and the hours also tell a story: where you live, and when you work.

## Two identities in one commit
Author and committer can differ, for example after a rebase or a merge on GitHub. `repo_leaks.py` checks both. A cleaned author with an old committer still leaks.

## Why patterns are not enough
The tool finds a key by its shape: a GitHub token starts with `ghp_`, a Google key with `AIza`. A password such as `Summer2026` has no shape, so no tool of this kind can find it. Real scanners, such as [gitleaks](https://github.com/gitleaks/gitleaks), add many more shapes and a measure of randomness. Use one of them for work.

## The architect's view
- **Collect less.** Data you never published needs no protection.
- **Stop it at the door.** A check before the commit is cheaper than a clean-up after the push.
- **Assume copies.** Public once means public for good. Plan to *replace* secrets, not to delete them.

## Where AI fits
A model can join scattered facts in seconds, and it can write a believable message from them. So "nobody would take the time to connect this" is no longer true. Use the same power for defence: give a model **your own** footprint table and ask which combinations worry it. Use a local model, because the table is private.
