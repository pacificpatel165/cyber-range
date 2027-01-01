# AI security: attacking and testing AI systems

Hands-on practice against LLM (Large Language Model) apps. It runs beside the numbered phases and has its own week numbers.

| Week | Topic | State |
| --- | --- | --- |
| [01](week-01-garak-first-scan/01-brief.md) | garak: your first LLM scan (prompt injection, then a fix, then a re-scan) | Built |
| [02](week-02-netmind-poisoned-notes/01-brief.md) | Poisoned notes: attack your own NetMind-AI assistant, and compare a prompt fix with a code fix | Built |
| [03](week-03-garak-contribution/01-brief.md) | Your first garak contribution: measure, check for duplicates, ask, then fix | Built |
| later | RAG (Retrieval-Augmented Generation) poisoning, vulnerable MCP (Model Context Protocol) servers | Ideas |

**Not the same as Phase 8.** Phase 8 uses AI to *help you* test. This track tests *the AI itself*.
**The defence side** is cyber-forge's `ai-security/README.md`.

## Choose the model

The same switch as NetMind-AI: `LLM_PROVIDER` in `ai-security/.env`.

| `LLM_PROVIDER` | Where it runs | `scan.py attack` (prompt injection) | `scan.py facts` (trick logic) |
| --- | --- | --- | --- |
| `ollama` (default) | your machine | Yes | Yes |
| `groq` | hosted | **Refused** | Yes |
| `gemini` | hosted | **Refused** | Yes |

**Why refused?** A hosted model is somebody else's system, and their terms are your scope:
- [Groq's policy](https://console.groq.com/docs/legal/ai-policy) forbids circumventing safety mechanisms, or prompting models to break its policies. You may contact Groq to ask for a research exception.
- [Gemini's terms](https://ai.google.dev/gemini-api/terms) forbid attempts to bypass its protective measures. On the free tier, Google may use your prompts, and people may review them. Never send anything private.

`facts` sends ordinary puzzles, not attacks. Terms change, so read them again before you scan a hosted model. Checked 30 December 2026: Groq's policy, and the Gemini terms in force from 20 November 2025, the newest copy that could be opened.

## Files

| File | What it does |
| --- | --- |
| `setup.sh` | Installs garak 0.18.0 in `~/.venvs/garak`, outside the repo |
| `.env.example` | Copy to `.env` and choose the provider. `.env` is git-ignored |
| `garak.yaml` | Keeps scans small and repeatable |
| `scan.py` | `check`, `attack`, `facts`, `report`, `hits`, `held` |

Raw reports go to `loot/garak/`, which is git-ignored. Do not commit them.
