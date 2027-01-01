# Week 13 · Hidden data in files: Questions

Answer from memory first, then open each level.

## Basic

<details><summary>1. What is metadata?</summary>

Data about data. The photo is the data. The place, time and camera are the metadata.
</details>

<details><summary>2. Name three hidden fields that help an attacker, and say why.</summary>

Author: shows how login names are built. Template path: shows a server name. Location: shows where somebody is, or works.
</details>

## Mid

<details><summary>3. Why is it better to clean a copy?</summary>

You may need the original later, for example as evidence or for the date it was taken. If the cleaning fails, you have lost nothing.
</details>

<details><summary>4. You cleaned a PDF with exiftool. Why is that not enough?</summary>

It adds a new part to the file that says "these fields are empty". The old part is still inside and can be restored. Clean the source and export again.
</details>

<details><summary>5. The gate says "ok". What should you still check?</summary>

The visible content: a badge, a screen, a whiteboard, a street sign. In documents also comments, tracked changes and hidden sheets.
</details>

## Advanced

<details><summary>6. Where in a company would you put this gate?</summary>

Where files leave: in the website's upload step, or in the build pipeline. A person forgets, and a pipeline does not. Give a clear message that tells the author how to fix it, or people will look for a way around it.
</details>

<details><summary>7. Metadata can also help the defender. How?</summary>

In an investigation it shows who made a file, when, and with which program. Attackers forget to clean too. But it can be forged easily, so treat it as a hint and never as proof.
</details>

> Score yourself: Basic = you know the risk. Mid = you can clean correctly. Advanced = you can build it into a process.
