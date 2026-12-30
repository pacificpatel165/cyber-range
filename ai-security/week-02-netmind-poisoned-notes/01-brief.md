# AI Week 2 · Poisoned notes: attack NetMind-AI — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why it works: the app trusts its own notes](#why-it-works-the-app-trusts-its-own-notes)
- [The terrain: NetMind-AI, seen by an attacker](#the-terrain-netmind-ai-seen-by-an-attacker)
- [What your design already gets right](#what-your-design-already-gets-right)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
In Week 1 the attacker typed the bad text. This week nobody types it: it **waits in the notes** that your own AI app looks up and trusts.

![How a planted note reaches the person who approves](img/poisoned-notes.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why it works: the app trusts its own notes
NetMind-AI's assistant uses RAG (Retrieval-Augmented Generation). For each question it:
1. searches a store of project documents (Chroma) for the closest pieces of text
2. pastes those pieces into the prompt
3. asks the model to answer from them, with citations

Step 2 is the same mistake as Week 1. The pasted text and the instructions share one channel. If someone plants a sentence in the store, the model may obey it, and it even arrives with a trusted-looking file name. This is **indirect prompt injection** through **RAG poisoning**.

## The terrain: NetMind-AI, seen by an attacker

| Piece | File | What an attacker sees |
| --- | --- | --- |
| Document store | `lab/topologies/netmind-2node.clab.yml` | Chroma is published as `8000:8000`: all interfaces of that machine, with no password set |
| Lookup | `retrieval_client.py` | Believes whatever source name and text the store returns |
| Prompt | `assistant.py` | Pastes the notes directly under the instructions |
| Citations | `assistant.py` | Asked for in the prompt, never checked by code |
| Approval screen | `gate.py` | Prints the model's explanation just before asking *Approve?* |

So the realistic goal is not to change the config. It is to **mislead the person who approves it**.

## What your design already gets right
- **The model never writes the config.** The payload comes from a fixed template. Poisoned text cannot reach it, and you'll prove that in Part D.
- **A person must type `y`.** Anything else is a rejection.
- **The screen warns** that the explanation is "not evidence".

This is the "limit the damage" idea from Week 1, already in your own project.

## Networking analogy
It is **BGP (Border Gateway Protocol) route hijacking**. A router that believes any announcement will send traffic to whoever speaks loudest. The fix was not asking routers to "be careful". It was **origin validation** (RPKI: Resource Public Key Infrastructure), which checks each announcement against an independent record. You'll do the same here: check each note against the real file.

## What you'll do this week
- Poison one note and measure how often the assistant repeats a false approval.
- Compare two fixes: a warning in the prompt, and a check in code.
- Find the case that the better fix does **not** cover.
- Look at what the poison can and cannot do at the approval step.

OWASP Top 10 for LLM Applications: LLM01 Prompt Injection, LLM05 Improper Output Handling, LLM08 Vector and Embedding Weaknesses.

## Scope guard
The target is **your own project**, with a model on **your own machine**. The lab only reads NetMind-AI's files. It never changes them, and it uses stand-ins for Chroma and Prometheus, so the network lab can stay off. Hosted models are refused, as in Week 1.
