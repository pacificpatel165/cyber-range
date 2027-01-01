# Week 15 · Phishing triage: Questions

Answer from memory first, then open each level.

## Basic

<details><summary>1. What is social engineering?</summary>

Making a person do something that helps the attacker, by using trust, hurry, fear or kindness.
</details>

<details><summary>2. Name four warning signs in a mail.</summary>

For example: an unknown or slightly wrong domain, a reply address somewhere else, a link that shows one name and opens another, and pressure to be quick or silent.
</details>

<details><summary>3. What do you do first when you typed your password on a wrong page?</summary>

Change it from another device, at once. Then end all sessions and tell somebody.
</details>

## Mid

<details><summary>4. Mail 3 passes SPF, DKIM and DMARC. How can a trap do that?</summary>

The attacker owns the look-alike domain and gave it correct records. The checks prove that the mail comes from `northqate.example`. They do not prove that this is the company you know.
</details>

<details><summary>5. Why must the call back use a number you already have?</summary>

The attacker writes the number in the mail, and answers it kindly.
</details>

<details><summary>6. Why are two Authentication-Results lines suspicious?</summary>

Each server on the way may add one, so two can be normal. But a sender can also write one before sending. Trust only the line with the name of your own server.
</details>

## Advanced

<details><summary>7. Does two-step login stop phishing?</summary>

It stops the use of a stolen password alone. A fake page can also ask for the code and use it within seconds. **Passkeys** and security keys resist this, because they are tied to the real site's name and do not answer on a fake one.
</details>

<details><summary>8. How do you measure if awareness training works?</summary>

Count how many people **report**, and how fast the first report comes. Counting only who clicked makes people hide mistakes, and you lose the early warning.
</details>

<details><summary>9. Design the payment process for a small company with two people.</summary>

One enters the payment, the other approves it. A new bank account always needs a call to the known number, and the call is written down. There is a limit for a single day. And the managing director follows the same rule, without exception.
</details>

> Score yourself: Basic = you protect yourself. Mid = you can explain a mail. Advanced = you can protect a company.
