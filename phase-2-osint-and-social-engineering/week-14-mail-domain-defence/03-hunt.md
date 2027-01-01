# Week 14 · Mail in your name: Hunt (your turn)

## The tasks
Write your own zone file, `osint-defense/private/zone-mine.txt`, and check it each time with:
```bash
python3 osint-defense/mail_check.py shop.example --zone osint-defense/private/zone-mine.txt
```
- [ ] **1.** A small shop uses one mail provider, `_spf.mailhost.example`. Make it pass with no BAD and no WEAK.
- [ ] **2.** Add a second SPF record for the newsletter. Why does everything break? Repair it.
- [ ] **3.** Set `p=reject; sp=none`. What is the hole?
- [ ] **4. Think:** the shop passes everything. A customer still gets a fake invoice "from the shop". Give two ways how.

## Hints

<details><summary>Hint: the shape of the file</summary>

```
shop.example         MX   10 mail.shop.example.
shop.example         TXT  "..."
_dmarc.shop.example  TXT  "..."
```

</details>

<details><summary>Answers</summary>

**1.**
```
shop.example         MX   10 mail.shop.example.
shop.example         TXT  "v=spf1 include:_spf.mailhost.example -all"
_dmarc.shop.example  TXT  "v=DMARC1; p=reject; np=reject; rua=mailto:dmarc@shop.example"
```
**2.** A domain may have **one** SPF record. Two give an error, so SPF fails for everybody, good senders too. Put both in one line: `v=spf1 include:_spf.mailhost.example include:_spf.newsletter.example -all`.

**3.** `sp=none` leaves every subdomain open. An attacker uses `billing.shop.example`.

**4.** From a look-alike domain (`sh0p.example`), from a stolen account at the shop, or with only the display name faked: `"The Shop" <someone@elsewhere.example>`. On a phone, many people see only the display name.

</details>

> **The lesson:** the records protect your **name**. They do not protect the **reader**. That needs the habits of next week.
