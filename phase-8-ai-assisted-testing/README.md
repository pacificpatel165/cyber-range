# Phase 8: Using AI to help you test (Weeks 65 to 68)

**Status: theory ready, no lab.** Start with [concepts.md](concepts.md), then practise at the places below. Keep your own notes in [notes.md](notes.md).

---

## Contents

- [Words used here](#words-used-here)
- [Topics](#topics)
- [Where to learn](#where-to-learn)
- [Rules](#rules)
- [When is it done?](#when-is-it-done)

---

## Words used here

| Word | Meaning |
| --- | --- |
| **LLM** | Large Language Model, the kind of AI behind chat assistants |
| **Agent** | An LLM that can run tools by itself |

## Topics

Learn both columns. Companies pay for the right one.

| Week | Topic | Learn the defence with it | Done |
| --- | --- | --- | --- |
| 65 | What AI is good and bad at in security work | Checking every claim against evidence | |
| 66 | AI for reading scan results and drafting reports | What must never be sent to a hosted model | |
| 67 | AI agents and tools: rights and limits | Human approval, least privilege, logs | |
| 68 | AI in code review, for finding and fixing | Tests that prove the fix | |

## Where to learn

| Place | Use it for |
| --- | --- |
| [OWASP GenAI Security Project](https://genai.owasp.org/) | risks of LLM programs and agents |
| Your own [ai-security/](../ai-security/README.md) weeks | you already attacked and repaired an AI system |
| NetMind-AI | your own example of an approval step |

Use the same routine as in Phase 3: [every sitting](../phase-3-web-and-burp/README.md#every-sitting).

## Rules

- Never send client data, keys or personal data to a hosted model. Check the provider's usage rules first.
- Only targets you own, or platforms that allow it. See [roe.md](../phase-0-range-setup/week-01-scope-and-rules/roe.md).
- Write your own words. Do not copy lessons or lab solutions into this public repo.

## When is it done?

- [ ] Each topic has five short answers in notes.md.
- [ ] I can explain three topics and their fixes aloud, without notes.
- [ ] The deliverable `ai-in-security/` exists: a short comparison: the same task with and without AI, and what the AI got wrong.
