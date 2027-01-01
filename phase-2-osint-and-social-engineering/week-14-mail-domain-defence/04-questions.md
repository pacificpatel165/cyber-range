# Week 14 · Mail in your name: Questions

Answer from memory first, then open each level.

## Basic

<details><summary>1. Who can write your address in a From line?</summary>

Anybody. The mail protocol does not check it. Only the three records and the receiver's checks can expose a fake.
</details>

<details><summary>2. Say what SPF, DKIM and DMARC each do, in one sentence.</summary>

SPF lists the servers that may send. DKIM signs the mail. DMARC compares both with the visible From line, and says what to do with fakes.
</details>

## Mid

<details><summary>3. Why is p=none not protection?</summary>

It asks receivers to report and do nothing else. Fakes are still delivered. It is the right **first** step and the wrong last one.
</details>

<details><summary>4. SPF passes, but DMARC fails. How?</summary>

SPF passed for another domain, the hidden bounce address. The From line shows a different one, so there is no alignment. This is exactly how a simple fake looks.
</details>

<details><summary>5. A forwarded mail often fails SPF. Why, and what saves it?</summary>

The forwarding server is not in the sender's list. DKIM still passes if the mail was not changed, and one aligned pass is enough for DMARC.
</details>

## Advanced

<details><summary>6. SPF allows 10 DNS lookups. Why does this limit exist, and what happens above it?</summary>

It stops a mail check from causing a flood of DNS questions. Above 10 the result is an error, so the check fails. Companies reach it by adding one `include` for each new service.
</details>

<details><summary>7. What did RFC 9989 change in practice?</summary>

It replaced RFC 7489 in May 2026. `pct`, `rf` and `ri` were removed, and `np`, `psd` and `t` are new. Old records still work, but not every receiver knows the new tags yet. So never rely on `np` or `t` alone.
</details>

<details><summary>8. A manager says: "We have DMARC reject, so we are safe from phishing." Your answer?</summary>

"Nobody can use **our exact name** any more, and that is a real gain. But look-alike names, stolen accounts and other people's names still reach our staff. We also need the call-back rule for payments."
</details>

> Score yourself: Basic = you know the words. Mid = you can read a result. Advanced = you can plan it for a company.
