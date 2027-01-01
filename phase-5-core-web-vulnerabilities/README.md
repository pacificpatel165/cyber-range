# Phase 5: Core web vulnerabilities (Weeks 30 to 48)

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
| **API** | Application Programming Interface: how programs talk to each other |
| **XSS** | Cross-Site Scripting |
| **CSRF** | Cross-Site Request Forgery |
| **SSRF** | Server-Side Request Forgery |
| **IDOR** | Insecure Direct Object Reference |
| **JWT** | JSON Web Token, a signed login ticket |
| **WAF** | Web Application Firewall |

## Topics

Learn both columns. Companies pay for the right one.

| Week | Topic | Learn the defence with it | Done |
| --- | --- | --- | --- |
| 30 to 31 | SQL injection | Parameterised queries, least database rights | |
| 32 | Command injection | Avoid the shell, allow-lists | |
| 33 to 34 | Cross-site scripting: reflected, stored, DOM | Output encoding, Content Security Policy | |
| 35 | CSRF | Tokens, SameSite cookies | |
| 36 | SSRF | Outgoing allow-lists, network separation | |
| 37 to 38 | Access control: IDOR, vertical and horizontal | Checks on the server for every object | |
| 39 | Path traversal and file upload | Safe file names, storage outside the web root | |
| 40 to 41 | Login, sessions and multi-factor weaknesses | Rate limits, safe session handling | |
| 42 | JWT and OAuth weaknesses | Strict signature and audience checks | |
| 43 | Business logic flaws | Abuse cases in design reviews | |
| 44 to 45 | API security and mass assignment | OWASP API Security Top 10, schemas | |
| 46 | Juice Shop review | Which weakness belongs to which OWASP Top 10 group | |
| 47 | Detection | What each attack looks like in web and WAF logs | |
| 48 | One real finding report | Evidence, risk, fix, retest | |

## Where to learn

| Place | Use it for |
| --- | --- |
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) | the main place: one topic page and labs for almost every row |
| [OWASP Cheat Sheets](https://cheatsheetseries.owasp.org/) | the fix for almost every row |
| [OWASP crAPI](https://owasp.org/projects/crapi) | Weeks 44 and 45, a practice API you run yourself |
| Your own Juice Shop and DVWA | free practice after the Academy labs |

Use the same routine as in Phase 3: [every sitting](../phase-3-web-and-burp/README.md#every-sitting).

## Rules

- crAPI is weak on purpose. Keep its ports on `127.0.0.1`, and never put it on a public server.
- Only targets you own, or platforms that allow it. See [roe.md](../phase-0-range-setup/week-01-scope-and-rules/roe.md).
- Write your own words. Do not copy lessons or lab solutions into this public repo.

## When is it done?

- [ ] Each topic has five short answers in notes.md.
- [ ] I can explain three topics and their fixes aloud, without notes.
- [ ] The deliverable `secure-web-lab/` exists: a small web app with each weakness repaired, and a test that proves each repair.
