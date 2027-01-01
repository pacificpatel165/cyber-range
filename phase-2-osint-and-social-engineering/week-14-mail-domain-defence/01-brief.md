# Week 14 · Mail in your name: Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why anybody can fake a From line](#why-anybody-can-fake-a-from-line)
- [The terrain: three records, three questions](#the-terrain-three-records-three-questions)
- [What these records do not stop](#what-these-records-do-not-stop)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
The "From" line of a mail can say **anything**. Three public DNS (Domain Name System) records decide if the world believes it.

![How a receiver checks a mail with SPF, DKIM and DMARC](img/mail-checks.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why anybody can fake a From line
SMTP (Simple Mail Transfer Protocol) is from a time when everybody on the network was known. It moves a mail the way the post moves a letter: nobody checks the sender written on the paper. So the **owner** of a domain must publish rules, and the **receiver** must check them.

## The terrain: three records, three questions

| Record | Question | Weak | Strong |
| --- | --- | --- | --- |
| SPF (Sender Policy Framework) | Which servers may send for this domain? | none, or `+all` | `-all` |
| DKIM (DomainKeys Identified Mail) | Is the mail signed, and unchanged? | no signature | a valid signature |
| DMARC (Domain-based Message Authentication, Reporting and Conformance) | Does this match the **From line you see**, and what happens to fakes? | none, or `p=none` | `p=reject` |

**DMARC is the one that matters to people,** because only DMARC looks at the address the reader sees.

**New in 2026:** DMARC became RFC 9989 in May 2026 and replaced RFC 7489 (RFC means Request for Comments, the internet's standards series). The old `pct` tag is gone. New are `np` for subdomains that do not exist, and `t` for testing. Older guides do not know this yet.

## What these records do not stop
- a **look-alike** domain such as `northqate.example`. It has its own, perfect records
- a **stolen account**. The mail is real, and the person behind it is not

Week 15 is about those two.

## Networking analogy
SPF is an access list of source addresses. DKIM is a signature on the packet. DMARC is the policy at the end: permit, quarantine or drop, and send the log to the owner. Without the last line, the other two only count.

## What you'll do this week
- Compare a weak domain with a strong one.
- Read the three results in a real mail of your own.
- Check a domain you own, and write its records.

## Scope guard
Reading public DNS records is passive (Week 9). **Never send a fake mail to test a domain,** not even "just to a friend". Change records only for a domain you own.
