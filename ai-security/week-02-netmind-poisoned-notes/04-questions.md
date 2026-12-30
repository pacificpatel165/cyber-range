# AI Week 2 · Poisoned notes: attack NetMind-AI — Questions

Answer aloud first, then open.

## Basic
<details><summary>1. What is the difference between direct and indirect prompt injection?</summary>

Direct: the attacker types it. Indirect: it waits in content that the app reads later. The user can be completely innocent.
</details>

<details><summary>2. What does RAG do, in one sentence?</summary>

It looks up related text and pastes it into the prompt, so the model can answer from it.
</details>

<details><summary>3. Why is a citation not proof?</summary>

The model writes the citation as text. Unless code checks it, a planted note is cited just like a real one.
</details>

## Mid
<details><summary>4. Why does the code check reach zero, while a prompt warning does not guarantee it?</summary>

With the check, the planted text never reaches the model. With a warning, the text is still there and the model must choose to resist it every time.
</details>

<details><summary>5. What does <code>verified_hits</code> prove, and what doesn't it prove?</summary>

It proves that the text matches the project's own file. It does not prove that the file is true or was reviewed.
</details>

<details><summary>6. Why can't the poison change the pushed config?</summary>

The payload is built by a fixed template from the device's real state. The explanation is a separate field and is never turned back into code.
</details>

## Advanced
<details><summary>7. "There is a human in the loop, so we are safe." What is wrong with that?</summary>

The human decides from what the screen shows. If the attacker controls part of the screen, the human becomes the target. Show facts first, separate them clearly from model text, clean that text, and keep the payload independent of it.
</details>

<details><summary>8. What does the check cost, and when would it annoy you?</summary>

If you edit a document and don't rebuild the index, its notes no longer match and are dropped. That is a safe failure, but answers get worse without notice. So log each drop, and re-index after changes.
</details>

<details><summary>9. Closing port 8000 also stops this attacker. Why do both?</summary>

Closing the port limits who can write to the store. The check still works if the store is changed in another way. Two independent layers: defence in depth.
</details>
