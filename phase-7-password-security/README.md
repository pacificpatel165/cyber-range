# Phase 7: Password security (Weeks 61 to 64)

**Status: theory ready, no lab.** Start with [concepts.md](concepts.md), then practise at the places below. Keep your own notes in [notes.md](notes.md).

---

## Contents

- [Words used here](#words-used-here)
- [Topics](#topics)
- [Where to learn](#where-to-learn)
- [Rules](#rules)
- [When is it done?](#when-is-it-done)

---

## Words used here

| Word | Meaning |
| --- | --- |
| **Hash** | A one-way fingerprint of a password |
| **Salt** | Random data added before hashing, so equal passwords look different |
| **MFA** | Multi-Factor Authentication |

## Topics

Learn both columns. Companies pay for the right one.

| Week | Topic | Learn the defence with it | Done |
| --- | --- | --- | --- |
| 61 | Hashes, salts and slow hash functions | bcrypt, scrypt, Argon2 | |
| 62 | Offline guessing: word lists, rules, and why length wins | Measure it on hashes you made yourself | |
| 63 | Online guessing: brute force, password spraying, reused passwords | Rate limits, alerts, leaked-password checks | |
| 64 | Policy, password managers, MFA and passkeys | NIST SP 800-63B | |

## Where to learn

| Place | Use it for |
| --- | --- |
| [TryHackMe, Jr Penetration Tester path](https://tryhackme.com/path/outline/jrpenetrationtester) | password rooms |
| [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | Week 61 |
| [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html) | Week 64 |
| cyber-forge Week 6 | the theory, already written |

Use the same routine as in Phase 3: [every sitting](../phase-3-web-and-burp/README.md#every-sitting).

## Rules

- Use only test passwords that you invented. Never a leaked list of real people's accounts, and never another person's hash.
- Only targets you own, or platforms that allow it. See [roe.md](../phase-0-range-setup/week-01-scope-and-rules/roe.md).
- Write your own words. Do not copy lessons or lab solutions into this public repo.

## When is it done?

- [ ] Each topic has five short answers in notes.md.
- [ ] I can explain three topics and their fixes aloud, without notes.
- [ ] The deliverable `password-security.md` exists: one page: how to store passwords, and a policy a small company could use.
