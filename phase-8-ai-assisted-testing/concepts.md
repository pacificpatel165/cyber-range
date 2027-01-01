# Phase 8: Using AI to help you test, the concepts

Read this first, then practise. Topic list and places to learn: [README.md](README.md). Facts checked on 1 January 2027.

This phase is about using AI as your **helper**. Attacking and repairing AI systems is the separate [ai-security/](../ai-security/README.md) track.

---

## Contents

- [Week 65: What AI is good and bad at](#week-65-what-ai-is-good-and-bad-at)
- [Week 66: Reading results and drafting reports](#week-66-reading-results-and-drafting-reports)
- [Week 67: Agents, and how to keep them small](#week-67-agents-and-how-to-keep-them-small)
- [Week 68: AI in code review](#week-68-ai-in-code-review)
- [Interview questions](#interview-questions)

---

## Week 65: What AI is good and bad at

| Good helper | Bad judge |
| --- | --- |
| Explains a tool's output | Says whether a finding is real |
| Writes the first draft of a script or report | Knows your scope and rules |
| Suggests what you forgot to check | Knows today's versions and CVE numbers |
| Changes the format of data | Counts exactly in long text |

**The main danger is a confident mistake.** A model can invent a CVE number, a command option or a source, and the sentence still sounds right.

**Rule of evidence:** AI may suggest, but only evidence may confirm. Each finding needs a request, an answer or a log line that *you* saw.

## Week 66: Reading results and drafting reports

**Before you paste anything, sort it:**

| Data | Hosted model | Local model |
| --- | --- | --- |
| Public text, your own lab output | Yes | Yes |
| Names, addresses, mail | Remove first | Carefully |
| Client data, scan results of a client | **No**, unless the contract allows it | Ask first |
| Passwords, keys, tokens | **Never** | **Never** |

**Scan results are untrusted text.** A web page that you scanned can contain a sentence written for your AI, such as an order to ignore a finding. This is **indirect prompt injection**, and you proved it in [AI Week 2](../ai-security/week-02-netmind-poisoned-notes/01-brief.md). So never let an AI that reads scan results also act on its own.

**A good request has four parts:** the role, the material, the exact output, and "say *unknown* when the material does not show it".

## Week 67: Agents, and how to keep them small

An agent is a model that may use tools. The risk grows with its rights, not with its intelligence. In the OWASP Top 10 for LLM Applications 2026, **excessive agency** is number 3.

| Question | Safe answer |
| --- | --- |
| Which tools? | Only those needed for this task |
| Which rights? | Read-only first |
| Which targets? | A fixed list **in code**, like `scope.txt` in your toolkit |
| Who approves changes? | A person, who sees the exact command |
| Can we explain it later? | A log of each step |

> **A rule in the prompt is a request. A rule in code is a control.** In your own test, a prompt warning still let 6 of 10 through. The check in code let 0 of 10 through.

NetMind-AI already has a good design: the model proposes, a fixed template builds the change, and a person approves. Use it as your example in interviews.

## Week 68: AI in code review

1. Ask for weaknesses, **with file and line**.
2. Read the line yourself. Is the claim true?
3. Write a test that **fails** because of the weakness.
4. Repair it, with or without AI.
5. The test passes, and so do all the old tests.

Without step 3, you only know that the code looks different. Also check every package name that AI suggests: some do not exist, and attackers register such names.

**Say when you used AI.** Many open projects ask for it. garak, for example, refuses changes made only by AI.

**Write your deliverable:** in `ai-in-security/`, take one lab report. Do the summary once alone and once with AI. Compare the time, the errors, and who found what.

## Interview questions

<details><summary>Would you let an AI agent run a penetration test alone?</summary>

No. It can help with reading and drafting. Scope, risky steps and the final judgement need a person. I would give it read-only tools, a target list in code, and a full log.
</details>

<details><summary>How do you check AI output?</summary>

I trace each claim to evidence that I can see. For code, I write a test that fails before the repair and passes after it. What I cannot confirm, I mark as unconfirmed.
</details>
