# Phase 9: Reporting, disclosure and routine, the concepts

Read this first, then practise. Topic list and places to learn: [README.md](README.md). Facts checked on 1 January 2027.

This phase has real exercises, because you already have real findings. The tools are in [reporting-kit/](../reporting-kit/README.md).

---

## Contents

- [Week 69: The report](#week-69-the-report)
- [Week 70: Risk, and CVSS](#week-70-risk-and-cvss)
- [Week 71: Telling an owner](#week-71-telling-an-owner)
- [Week 72: A routine that lasts](#week-72-a-routine-that-lasts)
- [Interview questions](#interview-questions)

---

## Week 69: The report

The report is the only thing the customer keeps. Good testing with a weak report is a weak test.

| Part | Reader | Length |
| --- | --- | --- |
| Summary | Manager | Half a page, no tool names |
| Scope and method | Both | What was tested, when, and **what was not** |
| Findings, worst first | Developer | One page each |
| Appendix | Developer | Raw output |

**Each finding answers six questions:** What is it? Where? How do we know? What could happen? How do we fix it? How do we check the fix?

| Weak sentence | Strong sentence |
| --- | --- |
| "The server is insecure." | "Anyone on the network can list the files in `/config`." |
| "Apache is old." | "The server reports 2.4.25. We did not confirm whether the distribution has repaired it." |
| "Critical!!" | "High: no login is needed, and the file holds a database password." |

**State facts and guesses separately.** "We saw" and "this could" are different sentences.

### Exercise 69 (40 min)

1. Open your `recon-toolkit/sample-report/my-cr-dvwa.md`.
2. Copy the [finding template](../reporting-kit/finding-template.md) and fill it in for **directory listing**. You have the evidence, the fix and the retest from Week 10.
3. Write a five-sentence summary for a manager. Use no word that your family would not know.

✅ **You should have** one finding page and one summary. Read the summary aloud. If you need to explain a word, replace it.

## Week 70: Risk, and CVSS

**CVSS** describes how bad a weakness is in general. **Risk** also asks about *this* company: is it public, what does it hold, is someone using it?

| Letter | Question | Values, from worse to better |
| --- | --- | --- |
| AV | From where? | N network, A nearby network, L local, P physical |
| AC | Is it hard? | L low, H high |
| PR | Which rights are needed first? | N none, L low, H high |
| UI | Must a person help? | N no, R yes |
| S | Does it reach beyond the weak part? | C yes, U no |
| C, I, A | Harm to secrecy, correctness, availability | H high, L low, N none |

| Score | Word |
| --- | --- |
| 9.0 to 10.0 | Critical |
| 7.0 to 8.9 | High |
| 4.0 to 6.9 | Medium |
| 0.1 to 3.9 | Low |
| 0.0 | None |

This is version 3.1, which you still meet in most reports. Version 4.0 is newer and uses other letters. Always write which version you used, and use the [official calculators](https://www.first.org/cvss/) for real work.

### Exercise 70 (30 min)

Run this in the **Ubuntu** window, in the repo folder:

```bash
python3 reporting-kit/cvss.py AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
```

✅ **You should see** `5.3 Medium`, and one line for each letter.

1. That line fits an open directory listing with harmless files. Now the folder holds a password file. Which letter changes? Predict the new word, then run it.
2. Score the other findings in your DVWA report.
3. Put them in the order *you* would fix them. If your order differs from the scores, write why in one sentence. That sentence is the real skill.

<details><summary>Answer for step 1</summary>

C goes from L to H. The score becomes `7.5 High`. If the password opens a system with write access, explain that in the text too.
</details>

## Week 71: Telling an owner

| Way | Meaning |
| --- | --- |
| **Coordinated disclosure** | You tell the owner privately, and publish after the repair or an agreed date |
| Full disclosure | You publish at once. Users are in danger before a repair exists |
| Silence | Nobody is protected |

**Before you look at all:** is there permission? A bug bounty page or a `security.txt` file gives rules and limits. Without permission, testing is not allowed, even with good intentions. In India, read Sections 43 and 66 of the Information Technology Act, 2000. This is not legal advice.

**If you notice a problem by accident:** stop. Do not test further, do not open other people's data, do not keep copies. Write down what you saw and report it.

**The path**

1. Look for the owner's security contact (`/.well-known/security.txt`, or the bug bounty page).
2. Send a short mail. Use the [template](../reporting-kit/disclosure-mail.md).
3. Wait, then remind them politely.
4. No answer? Ask **CERT-In** to coordinate. Its policy aims for a solution within 120 days from the first contact with the vendor.
5. Publish only when it is repaired or agreed, without data of other people.

**Never** ask for money in exchange for silence. That is blackmail, not a bounty.

### Exercise 71 (30 min)

Imagine that NorthGate, the invented company from Week 16, leaks a staff list. Fill in the disclosure mail for it. **Do not send it to anyone.** Then check: no threat, no demand, no private data, one clear step to see the problem.

## Week 72: A routine that lasts

| When | What | Time |
| --- | --- | --- |
| Each sitting | One lab or lesson, five lines of notes | 45 min |
| Weekly | Read one real incident report. Ask: which control would have stopped it? | 20 min |
| Weekly | Look at new entries in the KEV list | 10 min |
| Monthly | One public piece: a write-up, a fix or a tool | 2 hours |
| Every 3 months | Redo one old lab without notes | 1 hour |

**Public profile:** three finished things with clear texts are better than thirty half-finished ones.

### Exercise 72 (15 min)

Copy the table to your notes, change the times to your real week, and put the first two entries in your calendar.

## Interview questions

<details><summary>How do you explain a serious finding to a manager?</summary>

In business words: what could happen, how likely it is, what it costs to repair, and what I recommend. The technical proof goes to the developer's page.
</details>

<details><summary>A developer says your finding is not a problem. What do you do?</summary>

I show the evidence and repeat it with them. If they know something that I did not, I change the rating. If we still disagree, the risk owner decides, and the decision is written down.
</details>

<details><summary>The CVSS score is 9.8. Do we fix it first?</summary>

Usually it is near the top, but I check first whether the system is reachable, what it holds, and whether attackers use the weakness now.
</details>
