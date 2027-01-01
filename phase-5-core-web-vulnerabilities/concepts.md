# Phase 5: Core web vulnerabilities, the concepts

Read this first, then practise. Topic list and places to learn: [README.md](README.md). Facts checked on 1 January 2027.

This page explains each weakness from the builder's side: why it exists, how to repair it, and how to notice it. For the attack practice, use the places in [README.md](README.md#where-to-learn).

---

## Contents

- [One idea behind most of them](#one-idea-behind-most-of-them)
- [Weeks 30 to 34: Injection, when data becomes a command](#weeks-30-to-34-injection-when-data-becomes-a-command)
- [Weeks 35 and 36: Requests in someone else's name](#weeks-35-and-36-requests-in-someone-elses-name)
- [Weeks 37 and 38: Access control](#weeks-37-and-38-access-control)
- [Week 39: Files](#week-39-files)
- [Weeks 40 to 42: Login, sessions and tokens](#weeks-40-to-42-login-sessions-and-tokens)
- [Week 43: Business logic](#week-43-business-logic)
- [Weeks 44 and 45: APIs](#weeks-44-and-45-apis)
- [Week 46: The OWASP Top 10 of 2025](#week-46-the-owasp-top-10-of-2025)
- [Week 47: Detection](#week-47-detection)
- [Week 48: One real finding report](#week-48-one-real-finding-report)
- [Interview questions](#interview-questions)

---

## One idea behind most of them

> **The program trusts something that the user controls.**

Everything in a request can be changed by the sender: address, form fields, cookies, headers, hidden fields. Your telecom rule is the same: never trust a value because *your own* client normally sends it.

| Mistake | Weaknesses it causes |
| --- | --- |
| Data is mixed with commands | SQL injection, command injection, cross-site scripting |
| The server does not check who may do it | IDOR, broken access control, mass assignment |
| The server acts on someone else's behalf | CSRF, SSRF |
| The proof of identity is weak | Login, session and JWT weaknesses |

## Weeks 30 to 34: Injection, when data becomes a command

| Weakness | Where the input ends up | The repair |
| --- | --- | --- |
| **SQL injection** | In a database question | Parameterised queries |
| **Command injection** | In an operating system command | No shell. Pass a list of arguments, and use an allow-list |
| **Cross-site scripting** | In a page that another person opens | Output encoding. Content Security Policy as a second wall |

**The repair in code.** The command and the data travel separately, so data can never become a command:

```python
# database: the ? is filled by the driver, never by joining text
db.execute("SELECT name FROM users WHERE id = ?", (user_id,))

# operating system: a list, no shell, and only known names
if host in ALLOWED_HOSTS:
    subprocess.run(["ping", "-c", "1", host], check=True, timeout=5)
```

**Three kinds of cross-site scripting:** *reflected* (the input comes straight back), *stored* (it is saved and shown to others, the worst case) and *DOM* (the browser's own script puts it in the page).

**Second wall:** the database account of a web shop should not be able to drop tables or read other databases.

**Detection:** sudden database errors, a web server that starts a shell, Content Security Policy reports from browsers.

## Weeks 35 and 36: Requests in someone else's name

| | CSRF | SSRF |
| --- | --- | --- |
| Who is misused | The **user's browser** | The **server** |
| Why it works | The browser adds the login cookie by itself | The server can reach inner systems that you cannot |
| Repair | CSRF token, `SameSite` cookies, ask again for the password before big actions | Allow-list of targets, no free addresses, network rules for outgoing traffic |
| Detection | Changes without a visit to the form page | The web server contacts new or inner addresses |

**Network comparison:** SSRF is like a jump host that forwards for anyone who asks. Cloud servers have an inner address that gives out login keys, so an SSRF there can become a full account loss. That is why outgoing filters matter.

## Weeks 37 and 38: Access control

This is number 1 in the OWASP Top 10 of 2025.

| Kind | Example | Missing check |
| --- | --- | --- |
| **Horizontal** | Customer A opens customer B's invoice | "Is this object yours?" |
| **Vertical** | A normal user opens an administrator page | "Is this action allowed for your role?" |

**IDOR** is the horizontal kind: the number in the address is changed, and the server does not ask whose object it is.

**The repair:** put the owner into the question itself, and refuse by default.

```python
invoice = db.execute("SELECT * FROM invoices WHERE id = ? AND owner_id = ?",
                     (invoice_id, session_user_id)).fetchone()
if invoice is None:
    abort(404)          # same answer for "not yours" and "does not exist"
```

Hiding a button is not access control. Long random numbers help a little, but they do not replace the check.

**You know this already:** NACM (NETCONF Access Control Model) decides per user and per data node. A web app needs the same thinking.

**Detection:** one account that asks for many different object numbers, or many 403 and 404 answers for one user.

## Week 39: Files

| Direction | Risk | Repair |
| --- | --- | --- |
| The user names a file to **read** | They walk out of the allowed folder (path traversal) | Map an ID to a file name. Resolve the path, then check that it is still inside the folder |
| The user **uploads** a file | The server runs it, or the disk fills | New random name, size limit, check the real type, store outside the web root, never allow running |

## Weeks 40 to 42: Login, sessions and tokens

| Part | Common mistake | Good practice |
| --- | --- | --- |
| Login | Unlimited tries, "user does not exist" messages | Limits, same answer for every failure, MFA |
| Session | The same session number before and after login | New number at login, `HttpOnly`, `Secure`, `SameSite`, real logout |
| Reset | Links that never expire | One use, short life, tell the user |
| **JWT** | The server accepts the algorithm that the token names | Fix the algorithm on the server. Check signature, expiry, issuer and audience |
| **OAuth** | Loose return addresses | Exact match of the return address, PKCE (Proof Key for Code Exchange), `state` |

A JWT is **signed, not secret**. Anyone who holds it can read it. So never put a password or private data in it.

## Week 43: Business logic

Every request is valid, and the result is still wrong: a negative amount, a coupon used twice, step 3 without step 2. No scanner finds this, because nothing looks broken.

**Repair:** for each feature, write one **abuse case** next to the use case: "How could someone win from this unfairly?" Then make a test from it. Keep prices and state on the server. Use database transactions, so two requests at the same moment cannot both win.

## Weeks 44 and 45: APIs

An API has no buttons, so developers sometimes forget that users can call everything directly.

| Weakness | Meaning | Repair |
| --- | --- | --- |
| Object-level access | IDOR, in an API | Check the owner for every object |
| **Mass assignment** | The user sends an extra field such as `role`, and the server saves it | List the fields that may be set. Refuse unknown ones |
| Too much data | The API sends everything, and the app hides some of it | Return only what is needed |
| No limits | One user asks for a million rows | Page size, rate and cost limits |
| Forgotten versions | `/v1` still runs without the new checks | Keep a list of all APIs, and remove old ones |

**You know this already:** a YANG model refuses unknown leaves and wrong types. An OpenAPI schema does the same for a web API.

## Week 46: The OWASP Top 10 of 2025

| No. | Name | In this phase |
| --- | --- | --- |
| A01 | Broken Access Control (now includes SSRF) | Weeks 36 to 38 |
| A02 | Security Misconfiguration | Week 10 of Phase 1 |
| A03 | Software Supply Chain Failures | New. Old or harmful packages |
| A04 | Cryptographic Failures | Phase 7, cyber-forge Weeks 4 and 5 |
| A05 | Injection | Weeks 30 to 34 |
| A06 | Insecure Design | Week 43 |
| A07 | Authentication Failures | Weeks 40 to 42 |
| A08 | Software or Data Integrity Failures | Unsigned updates and unsafe data loading |
| A09 | Security Logging and Alerting Failures | Week 47 |
| A10 | Mishandling of Exceptional Conditions | New. For example, an error that leaves the door open |

Many older articles still show the 2021 list. Say the year when you mention it.

## Week 47: Detection

| Log | Look for |
| --- | --- |
| Web server | Many errors from one address, very long addresses, odd characters |
| Application | Denied access per user, failed logins, changes of role |
| Database | Syntax errors, questions never seen before |
| Outgoing network | The web server calls a new address |

A **WAF** blocks known patterns and gives you time. It does not repair the code.

**Log enough to answer four questions:** who, what, when, and did it work? Never log passwords, tokens or card numbers.

## Week 48: One real finding report

Use the [finding template](../reporting-kit/finding-template.md). The theory is in [Phase 9](../phase-9-reporting-and-disclosure/concepts.md).

## Interview questions

<details><summary>Why do parameterised queries stop SQL injection?</summary>

The database receives the command first and the data separately. The command is already fixed when the data arrives, so the data can only be a value.
</details>

<details><summary>What is the difference between authentication and authorisation?</summary>

Authentication asks who you are. Authorisation asks what you may do. IDOR happens when the first is checked and the second is forgotten.
</details>

<details><summary>We have a WAF. Do we still need to repair the code?</summary>

Yes. A WAF looks for known patterns, and it cannot know whether an invoice belongs to this user. It is useful as a second wall and while the repair is being written.
</details>
