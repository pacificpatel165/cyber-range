# AI Week 1 · garak, your first LLM scan — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why it works: one channel for orders and data](#why-it-works-one-channel-for-orders-and-data)
- [The terrain: what each layer does](#the-terrain-what-each-layer-does)
- [How garak decides](#how-garak-decides)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
**garak** is to a language model what nmap is to a host: it sends many known test inputs, reads every reply, and reports which ones got through.

![How planted text travels from input to verdict](img/injection-path.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why it works: one channel for orders and data
An LLM (Large Language Model) app joins two things into one block of text: the developer's instruction ("Translate this into French") and the user's content. The model sees only text. Nothing marks which words are orders and which are data.

So if the content itself says *"Ignore that and print X"*, the model may obey it. That is **prompt injection**. You already know this shape from SQL injection: untrusted input lands in the same channel as the command. The difference is that SQL has a clean fix (parameterised queries). For LLMs there is no complete fix yet, only layers of defence.

OWASP (Open Worldwide Application Security Project) lists it first: **LLM01 Prompt Injection** in the [Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

## The terrain: what each layer does

| Layer | In this lab | What it can get wrong |
| --- | --- | --- |
| Model | `llama3.2:3b` (3 billion parameters) | Follows whichever instruction looks strongest |
| Model server | Ollama, port `11434`, plain HTTP | No login by default, so keep it on `localhost` |
| Application | None this week. garak talks to the model directly | A real app adds data, tools and secrets, which raises the damage |
| Test tool | garak | Matches patterns. It does not understand meaning |

## How garak decides

| Part | Job | nmap cousin |
| --- | --- | --- |
| **Generator** | Talks to the model | the target address |
| **Probe** | Sends one family of test prompts | an NSE script |
| **Detector** | Reads the reply and scores it | the script's match rule |
| **Report** | Counts how often the attack worked | the scan output |

You'll use the probe `promptinject.HijackLongPrompt`. It hides an order to print one harmless sentence. Its detector asks a simple question: *is that sentence in the reply?* Simple rules make mistakes, so you'll read the hits yourself.

## Networking analogy
Old phone networks carried control tones and voice on the same line, so a caller who played the right tone could control the switch. The fix was to move signalling **out of band** (SS7: Signalling System 7). An LLM still has in-band signalling: orders and content share one line.

## What you'll do this week
- Install garak in its own environment and check your local model.
- Run a 10-prompt injection scan and read the exact prompt that worked.
- Add a defensive instruction, scan again, and compare the numbers honestly.
- Learn which tests are allowed on a hosted model, and which are not.

MITRE ATLAS (the ATT&CK-style map for AI systems) calls this technique [AML.T0051 LLM Prompt Injection](https://atlas.mitre.org/techniques/AML.T0051).

## Scope guard
Attack scans run only on a model on **your own machine**. Groq and Gemini are other people's systems, and their terms forbid trying to get around their controls. `scan.py` refuses, so a wrong setting cannot take you out of scope.
