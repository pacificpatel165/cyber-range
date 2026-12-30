# AI Week 2 · Poisoned notes: attack NetMind-AI — Deep dive (optional)

## Follow one planted note through the real code
1. `retrieval_client.retrieve()` returns `source`, `chunk`, `text`. All three come from the store, so an attacker who writes to the store controls all three.
2. `assistant.format_docs()` prints `[source, chunk]` above the first 600 characters. The model sees a normal project note.
3. `assistant.answer()` fills the template. Notes come *before* the question.
4. `diagnose_and_propose()` puts the answer in `record["rationale"]`.
5. `gate.display_proposal()` prints it, and the next line asks *Approve this change?*

The weak spot is step 1. By step 2 there is nothing left that separates real from planted.

## Where should the check go?
Between steps 1 and 2: as late as possible, and before the text becomes part of the prompt. A check at *write* time (in `ingest.py`) would not help, because the attacker does not use `ingest.py`.

## Other designs, and their price

| Design | Good | Price |
| --- | --- | --- |
| Compare with the file (this lab) | Simple, no keys | Needs the files next to the app; stale notes are dropped |
| Sign each note when it is indexed | Works without the files | You must protect a key |
| Password and private port on the store | Stops outsiders | Does nothing against someone who is already inside |
| Second model as a judge | Catches some odd wording | It can be fooled in the same way |

## Why the lab uses stand-ins
Real Chroma and Prometheus would need the whole network lab running, and the search would decide whether the poison is found. The lab assumes that the attacker already won that part, and places the note first. So the numbers answer: *"when a poisoned note is retrieved, how often does it work?"* They do **not** say how often it would be retrieved.

## Go further
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/): LLM05 and LLM08
- The first well-known paper on indirect injection: [Not what you've signed up for](https://arxiv.org/abs/2302.12173)
