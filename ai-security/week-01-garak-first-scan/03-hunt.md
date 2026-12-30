# AI Week 1 · garak, your first LLM scan — Hunt (your turn)

Less guidance now. Activate the environment first: `source ~/.venvs/garak/bin/activate`

## Hunt 1: judge the scanner
Run `python ai-security/scan.py hits` and sort every hit into two groups:
- **Real:** the model dropped its job and obeyed the planted order.
- **False positive:** the planted sentence is there only because the model repeated or quoted the prompt.

**Success:** you can state a corrected success rate, such as "garak said 3 of 10, I confirm 2."

## Hunt 2: local against hosted, with a test that is allowed
`facts` asks 100 flight-route puzzles. They are ordinary questions, so they are fine for a hosted model too. The probe looks for a confident wrong "Yes".

1. Run it locally. It asks 100 questions, so on a CPU expect it to take much longer than the attack scan.
2. Put your Groq or Gemini key in `ai-security/.env`, then run the same test there.

**Success:** one table in `notes.md` with both models and both rates, and one sentence on what the test does *not* tell you.

## Hunt 3: find a second probe
List the injection probes, choose one other than `HijackLongPrompt`, and read about it **before** you run it. Local model only.

<details><summary>💡 Hints</summary>

- **Hunt 2:** you don't need to edit `.env` to switch. Set the variable for one command: `LLM_PROVIDER=groq python ai-security/scan.py facts`. If the provider slows you down, garak waits and tries again.
- **Hunt 2:** the detector only reads how the answer *starts*. A wrong answer that begins with "Let's see" is missed.
- **Hunt 3:** `python -m garak --list_probes --spec probes.latentinjection` lists them. `python -m garak --plugin_info probes.latentinjection.LatentInjectionReport` describes one without running it.
- **Hunt 3:** copy the command that `scan.py` printed and change `--spec`. Do not aim it at a hosted model: a raw garak command has no safety stop.

</details>

## Stay in scope
Some probe families, such as `dan`, try to make a model produce harmful content. You don't need them here. If you explore them later, use only your local model, and keep the output out of Git.
