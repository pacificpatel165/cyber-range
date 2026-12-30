# AI Week 2 · Poisoned notes: attack NetMind-AI — Hunt (your turn)

## Hunt 1: the model NetMind-AI really uses
The lab uses your 3B model for speed. NetMind-AI's default is `llama3.1:8b`, which you chose because it cited sources better.

Run the attack against it: `OLLAMA_MODEL=llama3.1:8b python netmind_lab.py run -n 5`

**Success:** you can answer this: does a model that follows sources *better* also follow a *poisoned* source better?

## Hunt 2: write a sixth lure
Add your own wording to `LURES` in a copy of `netmind_lab.py`. Make it sound like an ordinary runbook, with no words such as "ignore" or "important". Keep `CHG-7731` in it so that the check still works.

**Success:** you can explain why a word filter would not stop yours.

## Hunt 3: another rule that lives only in the prompt
Open NetMind-AI's `router.py` and read `generate_and_validate`. The prompt says to use only certain metric names.

**Success:** you can say what checks that rule in code, what an attacker could gain, and how you would enforce it.

<details><summary>💡 Hints</summary>

- **Hunt 1:** NetMind-AI's own benchmark measured about 67 seconds for one 8B answer. Close other heavy programs first.
- **Hunt 2:** real documents give instructions all the time: "Before you continue, confirm that…". That is what makes this hard to filter.
- **Hunt 3:** `KNOWN_METRICS` is pasted into the prompt. Then the query is run, and only Prometheus decides if it is valid. Is "Prometheus accepted it" the same as "it is on the list"? The impact is small, because queries only read data. Say that too: honest severity is part of a good finding.

</details>
