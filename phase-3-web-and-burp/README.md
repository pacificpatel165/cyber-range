# Phase 3: Web applications and Burp Suite (Weeks 17 to 24)

**Status: placeholder.** This repo has no lessons for Phase 3. You learn it at PortSwigger Web Security Academy, and you keep your own notes here, in [notes.md](notes.md).

Facts about PortSwigger checked on 1 January 2027.

---

## Contents

- [Words used here](#words-used-here)
- [What PortSwigger is](#what-portswigger-is)
- [Set up once](#set-up-once)
- [Every sitting](#every-sitting)
- [Rules](#rules)
- [Plan for Weeks 17 to 24](#plan-for-weeks-17-to-24)
- [When is Phase 3 done?](#when-is-phase-3-done)

---

## Words used here

| Word | Meaning |
| --- | --- |
| **PortSwigger** | The company that makes Burp Suite |
| **Academy** | Web Security Academy, its free training site |
| **Burp Suite** | A program that shows you the traffic between your browser and a website |
| **Lab** | A practice website, started for you by the Academy, that you are allowed to attack |
| **Learning path** | Lessons and labs on one subject, in a good order |

## What PortSwigger is

The [Academy](https://portswigger.net/web-security) is free. You read a short lesson, then you practise it in a lab. A free account saves your progress.

**Burp Suite Community Edition** is the free version. PortSwigger support has said it is enough for about 95% of the labs. A few need the paid version: skip those.

## Set up once

1. Create a free account on the [Academy](https://portswigger.net/web-security).
2. Install the newest **Burp Suite Community Edition** on **Windows**, from portswigger.net. It does not go in the Kali container, which has no screen.
3. Open Burp and sign in with the same account. Since November 2026 the labs also open inside Burp, in the Academy tab, and your progress comes with you.
4. Do the official [Burp Suite getting started tutorial](https://portswigger.net/burp/documentation/desktop/getting-started).
5. Open [Getting started with the Academy](https://portswigger.net/web-security/getting-started) and choose a beginner learning path.

✅ **You should see** your first finished lab on your Academy dashboard.

## Every sitting

1. Open your learning path and take the next lesson (30 to 45 minutes).
2. Try the lab yourself before you look at the solution.
3. Answer five questions in [notes.md](notes.md), under **My capture**:

| Question | Why it matters |
| --- | --- |
| What was the weakness? | You can name it |
| Why did it exist? | You understand the code |
| What could an attacker gain? | You can explain the risk to a manager |
| How do you fix it? | This is what companies pay for |
| How would you see it in the logs? | This is the detection half |

**Stuck for 20 minutes?** Read the solution, close it, and do the lab again from the start. Write down what you missed.

## Rules

- Use what you learn **only** on Academy labs and on your own `labs/` targets. Never on another website, not even one request. See [roe.md](../phase-0-range-setup/week-01-scope-and-rules/roe.md).
- Burp can see everything your browser sends through it. Do not log in to your bank or your mail through it.
- Do not copy lessons or lab solutions into this public repo. Write your own words.

## Plan for Weeks 17 to 24

One learning path may take more than one week. That is fine: your dashboard is the real progress list.

| Weeks | Do this |
| --- | --- |
| 17 | Set up, and the Burp getting started tutorial |
| 18 to 23 | Beginner learning paths, in the order the Academy suggests. Entry-level labs first |
| 24 | Review: choose your three best notes and turn them into a short report |

**The defence side** is in cyber-forge, Weeks 18 to 22: web foundations, injection, browser attacks, login sessions and API (Application Programming Interface) security.

## When is Phase 3 done?

- [ ] The Burp tutorial is finished.
- [ ] You finished at least three beginner learning paths.
- [ ] notes.md has your five answers for each lab you solved.
- [ ] You can explain three weaknesses and their fixes aloud, without notes.
- [ ] Your short report is in this folder. **This is the Phase 3 deliverable.**
