# Week 15 · Phishing triage: Run (the mission)

> **Scope:** the six training mails, and mails in your own spam folder, as **text only**.
> **Window:** your normal Ubuntu window (user `pingp`), in the repo folder. No range needed.
>
> **Three safety rules:** never click a link, never open an attachment, never answer.

---

## Contents

- [Part A: your eyes first (~12 min)](#part-a-your-eyes-first-12-min)
- [Part B: the tool's opinion (~6 min)](#part-b-the-tools-opinion-6-min)
- [Part C: the one that passes everything (~8 min)](#part-c-the-one-that-passes-everything-8-min)
- [Part D: one of your own (~8 min)](#part-d-one-of-your-own-8-min)
- [Part E: when it has already happened (~4 min)](#part-e-when-it-has-already-happened-4-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 25 seconds), then type it yourself**

![Terminal replay. Week 15: one is caught, one passes every check](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A: your eyes first (~12 min)
You work in accounts at **NorthGate Office Supplies** (`northgate.example`). You really deal with **Cloudbox** (`cloudbox.example`) and **Papermills** (`papermills.example`). Your boss is Ravi Menon.

```bash
cd ~/MyWorkSpace/AI_Projects/Cyber-Range
less osint-defense/samples/mail-1.eml        # q leaves. Then mail-2 to mail-6
```
For each mail decide: **trap**, **fine** or **check first**. Write it down before you go on.

| Mail | Your decision | The one line that decided it |
| --- | --- | --- |
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |

**Where to look, in this order:**
1. `From:` Read the part after the `@`, letter by letter.
2. `Reply-To:` Is it the same organisation?
3. `Authentication-Results:` Only the line that begins with **your own** server, `mx.northgate.example`.
4. The link: what it **shows** and where it **goes** (`href=`).
5. The text: hurry, secrecy, money, password.

---

## Part B: the tool's opinion (~6 min)
```bash
python3 osint-defense/phish_triage.py osint-defense/samples/mail-*.eml \
  --trusted northgate.example --trusted cloudbox.example --trusted papermills.example \
  --my-server mx.northgate.example
```
- `--trusted` names a domain you really deal with. The tool searches for names that **look like** it.
- `--my-server` is the name of your own mail server. Results from any other server are ignored.

> ✅ **You should see** three `LIKELY PHISHING`, one `CHECK BY ANOTHER CHANNEL` and two with no warning sign.

Compare with your table. Where you and the tool disagree, read the mail again.

<details><summary>What each mail is: open after you compared</summary>

| Mail | Truth | The lesson |
| --- | --- | --- |
| 1 | Trap | Many signs at once: a failed check, a link that shows one name and opens another, a zero in place of an "o" |
| 2 | Fine | An ordinary supplier mail. Not everything is an attack |
| 3 | Trap | `north`**q**`ate`, with a q. SPF, DKIM and DMARC **all pass**, because the attacker owns that domain |
| 4 | Fine | It asks for nothing. That is a good sign for a service mail |
| 5 | **Trap** | See Part C |
| 6 | Trap | There are two result lines. The good one was added by the attacker. Only your own server's line counts |

</details>

---

## Part C: the one that passes everything (~8 min)
Open mail 5 again. The sender is the true address of a true supplier. Every check passes. The order number is right.
```bash
grep -E '^(From|Return-Path|Authentication)' osint-defense/samples/mail-5.eml
```
In this story somebody stole Meera's password, read her mail for two weeks, and then wrote **from her real account**. This is called BEC (Business Email Compromise). It often costs far more than a simple trap, because it asks for a normal payment.

> ✅ **Write this in your notes:** no header can show it. Only a **second channel** can.

**Rule 1, call back.** For money, a new bank account, a password or a code: call the person on the number you **already have**. Not the number in the mail.

**Rule 2, two people.** A new bank account is never changed by one person alone.

---

## Part D: one of your own (~8 min)
Take a mail from your **spam folder**. In Gmail: the three dots, **Show original**, then **Download original**. Do not click anything inside the mail.
```bash
mkdir -p osint-defense/private
cp "/mnt/c/Users/<you>/Downloads/<name>.eml" osint-defense/private/spam.eml
python3 osint-defense/phish_triage.py osint-defense/private/spam.eml
```
> ✅ **You should see** the real sender and one or more signs. Or no sign at all, and then ask yourself why Gmail still moved it to spam.

The file stays in `private/`, because it contains your address.

---

## Part E: when it has already happened (~4 min)
Speed matters more than shame. In this order:

| Situation | First step | Then |
| --- | --- | --- |
| You typed a password | change it from **another** device | end all sessions, switch on two-step login |
| You gave a code or paid | **call your bank now.** In India also call **1930** | report on [cybercrime.gov.in](https://cybercrime.gov.in) |
| You opened a file | disconnect from the network, leave the computer on | tell your IT team |
| Nothing, you only noticed it | report it with the mail program's **Report phishing** button | tell your colleagues: others got it too |

A company in India can also report an incident to CERT-In (Indian Computer Emergency Response Team) at `incident@cert-in.org.in`.

---

## What "done" looks like
You can take a mail apart without touching it. And you know the limit: a clean result means "ask another way", not "safe".
