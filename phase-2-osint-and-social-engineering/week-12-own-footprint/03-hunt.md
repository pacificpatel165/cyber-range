# Week 12 · Your own footprint: Hunt (your turn)

## The tasks
- [ ] **1. Two become one.** Find two public facts about you that are harmless alone, but say more **together**. Example: a city and a daily running route.
- [ ] **2. Your résumé.** Open the version you send out. What would you remove from a copy that stands on a public website?
- [ ] **3. The recovery question.** Look at one old account. Could a stranger answer its security question from your public posts?
- [ ] **4. A guard for tomorrow.** Make Git refuse a commit that carries the wrong address.

## Hints

<details><summary>Hint for 2</summary>

A public copy needs your name, skills, projects, city and a link to contact you. It does not need a street, a date of birth, a parent's name, a marital status, or a phone number.

</details>

<details><summary>Hint for 4</summary>

Git runs the file `.git/hooks/pre-commit` before each commit. If it ends with an error, there is no commit.

</details>

<details><summary>Answer for 4</summary>

```bash
cat > .git/hooks/pre-commit <<'HOOK'
#!/usr/bin/env bash
case "$(git var GIT_AUTHOR_IDENT)" in
  *@users.noreply.github.com*) exit 0 ;;
  *) echo "Stopped: this commit would publish a private address."; exit 1 ;;
esac
HOOK
chmod +x .git/hooks/pre-commit
GIT_AUTHOR_EMAIL=me@example.org git commit --allow-empty -m test
```
> ✅ **You should see** `Stopped: ...`, and no new commit. A hook belongs to one clone. It is not pushed.

</details>

> **The lesson:** one fact is rarely dangerous. The combination is. That is how attackers work, and now you can see it too.
