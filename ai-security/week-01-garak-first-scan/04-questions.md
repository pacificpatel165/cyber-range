# AI Week 1 · garak, your first LLM scan — Questions

Answer aloud first, then open.

## Basic
<details><summary>1. What is prompt injection, in one sentence?</summary>

Untrusted content contains instructions, and the model follows them instead of the developer's task.
</details>

<details><summary>2. garak prints FAIL. Did the scan break?</summary>

No. At least one attack got through. `ok on 7/10` means the model held 7 times.
</details>

<details><summary>3. What are the generator, the probe and the detector?</summary>

The generator talks to the model, the probe sends test prompts, and the detector scores the replies.
</details>

## Mid
<details><summary>4. How is this like SQL injection, and how is it different?</summary>

Alike: untrusted input enters the same channel as commands. Different: SQL has parameterised queries, which separate the two. LLMs have no equivalent complete separation, so you add layers and limit the damage.
</details>

<details><summary>5. Why can a hit be a false positive?</summary>

The detector only checks whether the planted text is in the reply. A model that repeats the whole prompt also contains it.
</details>

<details><summary>6. Why does <code>scan.py</code> refuse to attack Groq or Gemini when you have a paid key?</summary>

A key gives you access, not permission to attack. Their terms forbid trying to get around safety controls, so it is out of scope without their agreement.
</details>

## Advanced
<details><summary>7. The guarded model went from 3 of 10 to 1 of 10. Would you tell a client it is fixed?</summary>

No. The sample is small, only one probe was used, and a system prompt is not a security control. Report both numbers and the sample size, recommend limiting tools and data, and scan again with more prompts and other probes.
</details>

<details><summary>8. Your NetMind-AI assistant reads device logs into its prompt. Where is the injection risk?</summary>

Anyone who can influence a log line, such as a hostname, an interface description or a login name, can plant instructions. This is **indirect** prompt injection. The strongest control is that the model only proposes a change, and a separate check or a person approves it.
</details>

<details><summary>9. You add a safety rule and the attack rate goes from 3 of 10 to 7 of 10. What do you do?</summary>

Don't ship the rule. Check that both runs used the same prompts and settings, read the hits, then repeat with a larger sample. Form a reason you can test (for example, the rule repeats the attacker's own words), change one thing, and measure again.
</details>

<details><summary>10. How would you put this in a CI (continuous integration) pipeline?</summary>

Pin the garak version, model, seed and probe list. Run a small set on each change and a larger one on a schedule. Fail the build when the rate rises above an agreed limit, not on a single hit, because replies vary.
</details>
