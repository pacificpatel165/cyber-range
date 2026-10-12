# Session 4 · Methodology map — Questions

Answer without looking, then click **Show … answers** under each level.

## Basic (recall + understanding)
1. What do the acronyms **ATT&CK** and **OSINT** stand for in full?
2. In ATT&CK terms, what is the difference between a **tactic** and a **technique**?
3. Name the seven stages of the Cyber Kill Chain in order.

<details><summary>Show Basic answers</summary>

1. ATT&CK = Adversarial Tactics, Techniques and Common Knowledge (by MITRE). OSINT = Open-Source Intelligence.
2. A **tactic** is the attacker's *goal* at a step (the "why" — e.g. Privilege Escalation). A **technique** is *how* they achieve it (e.g. `T1055` Process Injection). One tactic has many techniques.
3. Reconnaissance → Weaponisation → Delivery → Exploitation → Installation → Command and Control (C2) → Actions on Objectives.

</details>

## Mid (apply + analyse — scenario based)
1. You run `nmap -sV` against a lab host and discover an outdated web server. Which ATT&CK tactic is this action, and which tactic would *using* a known exploit for that server be?
2. Why is naming the tactic of each action useful when you later write the engagement report?

<details><summary>Show Mid answers</summary>

1. The scan is **Reconnaissance / Discovery**. Using a known exploit against the discovered service is **Initial Access** (and the code running is **Execution**).
2. Because a report structured by ATT&CK tactic maps your findings directly onto what defenders use to build detections — it turns "I found a bug" into "here's the technique, here's where your coverage is missing." It's also how a blue team reproduces and prioritises your findings.

</details>

## Advanced (design + evaluate — architect level)
1. You're designing detection coverage for a platform like NetMind. How would you use the ATT&CK matrix to decide *where* to invest in logging and alerting first?

<details><summary>Show Advanced answers</summary>

1. Build an ATT&CK **coverage matrix**: list the techniques most relevant to your platform's architecture (e.g. for a NETCONF/RESTCONF control plane — Valid Accounts, Credential Access, abuse of management interfaces, Lateral Movement across the fabric), then score your current telemetry against each. Invest first where **high-likelihood, high-impact techniques meet zero detection** — the gaps that an attacker would reach early in the chain (Initial Access, Credential Access, Privilege Escalation) and that your current logs can't see. This is threat-informed defence: let the attacker's own playbook prioritise your controls, rather than logging everything evenly.

</details>
