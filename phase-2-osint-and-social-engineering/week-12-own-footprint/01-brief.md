# Week 12 · Your own footprint: Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why start with yourself](#why-start-with-yourself)
- [The terrain: how details become public](#the-terrain-how-details-become-public)
- [Visible is not always bad](#visible-is-not-always-bad)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
Before you protect a company, look at yourself the way a **stranger** does, then decide what should stay.

![Four places where your details become public](img/own-footprint.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why start with yourself
OSINT (Open Source Intelligence) is the art of learning from public information. Attackers use it to make a message believable: your name, your project, your colleague. You are the only person you may audit without asking anybody. And you will find something real: this lesson was written after a look at this repo's own history, and there was something to find.

## The terrain: how details become public

| Place | How they get there | Can you remove them? |
| --- | --- | --- |
| Git history | every commit carries a name and an email address | hard: others may have copies |
| Profiles and posts | you wrote them | yes |
| Documents | a résumé, a slide deck, a PDF | yes, but copies stay |
| Other people's pages | events, forums, data leaks | sometimes, on request |

## Visible is not always bad
If you want to be found for work, some facts **should** be public. The goal is not to vanish. The goal is that **you** decide.

| Keep public | Think twice | Never |
| --- | --- | --- |
| name, skills, projects, city | phone number, personal email address | home address, date of birth, ID numbers, travel dates |

## Networking analogy
It is an external scan of your own network. You know what you *meant* to expose. The scan shows what you *did* expose.

## What you'll do this week
- Check what your Git repos tell strangers, and fix it for the future.
- Search for yourself in a structured way.
- Decide, line by line: keep, hide or remove.

## Scope guard
**Only yourself.** Do not search for a friend, a colleague or a recruiter "to practise". Building a file about another person is not training, and can be illegal. Your results are private: they go in `osint-defense/private/`, which Git ignores.
