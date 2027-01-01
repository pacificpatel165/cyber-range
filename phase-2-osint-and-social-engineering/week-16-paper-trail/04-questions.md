# Week 16 · Paper trail: Questions (all of Phase 2)

Some answers mention the case, so do the exam first. Answer from memory, then open each level.

## Basic

<details><summary>1. Why are eight harmless facts dangerous together?</summary>

Each fills a gap in the same story: who, when, how the address looks, what will be believed. The attacker needs the story, not the facts.
</details>

<details><summary>2. Name three things that should not be in a job advert.</summary>

Product versions, names of internal servers, and planned changes such as "we upgrade next year". The last one says that the system is old **now**.
</details>

## Mid

<details><summary>3. Which is stronger: removing the travel dates, or the call-back rule?</summary>

The rule. Dates will leak again in another way. The rule works even when the attacker knows everything. Do both, and do the rule first.
</details>

<details><summary>4. An engineer needs help in a public forum. What may be posted?</summary>

The error and the product, with invented names and addresses: `server1`, `192.0.2.10`, `example.com`. And from an account that does not name the company.
</details>

<details><summary>5. What do you do with a fact that cannot be deleted?</summary>

Assume the attacker has it. Change what it describes: switch the old machine off, replace the key, rename or protect the server.
</details>

## Advanced

<details><summary>6. Put the eight facts in order of importance for the owner.</summary>

One good order: who pays and when that person is away, the weak DMARC record, the old VPN name with the known version, the backup and file server, and last the login pattern. The argument is **damage** first, then **how easy** it is to use.
</details>

<details><summary>7. How would you check this every three months without much work?</summary>

Run `mail_check.py` and a certificate log query on a schedule, and report only the **difference** (Week 10). Put `metadata_gate.py` into the publishing step. Read new adverts and posts by eye, with the one-page policy beside you.
</details>

<details><summary>8. The owner says: "So we should publish nothing." Your answer?</summary>

"No. Customers and new colleagues must find you. Publish what helps them, and leave out what only helps a thief: versions, server names, duties, dates."
</details>

> Score yourself: Basic = you see the risk. Mid = you can fix it. Advanced = you can advise the owner.
