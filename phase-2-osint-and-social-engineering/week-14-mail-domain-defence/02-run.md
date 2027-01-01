# Week 14 · Mail in your name: Run (the mission)

> **Scope:** public DNS records, and your own mailbox.
> **Window:** **Kali**, because `dig` is there.
> ```bash
> cd ~/MyWorkSpace/AI_Projects/Cyber-Range && bash labs/range-up.sh && bash labs/attack.sh
> ```

---

## Contents

- [Part A: weak against strong (~8 min)](#part-a-weak-against-strong-8-min)
  - [A1. Read them yourself first](#a1-read-them-yourself-first)
  - [A2. After the fix](#a2-after-the-fix)
  - [A3. The records, piece by piece](#a3-the-records-piece-by-piece)
- [Part B: the real internet, passively (~7 min)](#part-b-the-real-internet-passively-7-min)
- [Part C: read your own mail (~10 min)](#part-c-read-your-own-mail-10-min)
- [Part D: write the fix (~7 min)](#part-d-write-the-fix-7-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 25 seconds), then type it yourself**

![Terminal replay. Week 14: the same company, weak and strong](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A: weak against strong (~8 min)
Two text files hold the records of an invented company, before and after the fix. No network is used.

### A1. Read them yourself first
```bash
cat osint-defense/samples/zone-weak.txt
```
Say out loud what each line means. Then ask the tool:
```bash
python3 osint-defense/mail_check.py northgate.example --zone osint-defense/samples/zone-weak.txt
```
> ✅ **You should see** `BAD   DMARC: p=none only watches. Fakes are still delivered`.

### A2. After the fix
```bash
python3 osint-defense/mail_check.py northgate.example --zone osint-defense/samples/zone-strong.txt
diff osint-defense/samples/zone-weak.txt osint-defense/samples/zone-strong.txt
```
> ✅ **You should see** `well protected against a fake From address`. Two changed lines make that difference.

### A3. The records, piece by piece
`v=spf1 include:_spf.mailhost.example -all`

| Piece | Meaning |
| --- | --- |
| `v=spf1` | this is an SPF record |
| `include:` | also allow the servers that this provider lists |
| `-all` | everybody else: **fail**. `~all` is "suspicious", `?all` is "no opinion", `+all` is "everybody may" |

`v=DMARC1; p=reject; np=reject; rua=mailto:dmarc@northgate.example`

| Piece | Meaning |
| --- | --- |
| `p=` | what to do with fakes: `none`, `quarantine` (spam folder) or `reject` |
| `np=` | the same for subdomains that do not exist, such as `pay.northgate.example` |
| `rua=` | where receivers send a daily summary |

The DMARC record does not live at the domain itself. It lives at the name `_dmarc.` in front of it.

---

## Part B: the real internet, passively (~7 min)
```bash
dig +short TXT example.com
dig +short TXT _dmarc.example.com
python3 osint-defense/mail_check.py example.com
```
- `dig` asks a DNS question. `TXT` is the record type, and `+short` prints only the answer.

> ✅ **You should see** the same facts from `dig` and from the tool. `example.com` is a reserved name that belongs to nobody's business, so it is safe to practise on. Its records can change.

**If it says `Could not check`,** there is no result. The tool never turns a failed question into "no record". Check your internet access and try again.

Now check a domain **you own**, if you have one:
```bash
python3 osint-defense/mail_check.py <your-domain>
```

---

## Part C: read your own mail (~10 min)
Open a mail from your bank or a shop in your mailbox, in the browser. In Gmail: the three dots, then **Show original**.

> ✅ **You should see** three lines near the top: `SPF: PASS`, `DKIM: PASS`, `DMARC: PASS`, each with a domain.

Now look for three things:
1. Is the **DKIM domain** the same as the one in the From line?
2. Is the **SPF domain** different? Newsletters are often sent by another company. That is normal.
3. Find `Authentication-Results:` in the long text. Your own mail server wrote it.

**Alignment** is the key word. DMARC passes if SPF **or** DKIM passes **for the same domain as the From line**. A pass for a stranger's domain counts for nothing.

---

## Part D: write the fix (~7 min)
For a domain you own, or for `northgate.example`, write the plan in this order. **Do not start with reject:** you could block your own invoices.

| Step | Record | Wait until |
| --- | --- | --- |
| 1 | list everybody who sends mail for you: office mail, newsletter, shop, printer | the list is complete |
| 2 | SPF with all of them, and DKIM switched on at each | a test mail shows PASS for both |
| 3 | `p=none` with `rua=` | the reports show only senders you know |
| 4 | `p=quarantine` | two quiet weeks |
| 5 | `p=reject; np=reject` | done. Keep reading the reports |

**A domain that sends no mail** can go straight to the end:
```
example-parked.example         TXT  "v=spf1 -all"
_dmarc.example-parked.example  TXT  "v=DMARC1; p=reject; np=reject"
```

**The detection half** is the `rua` report. It tells you **who in the world sends mail in your name**, including people you never heard of.

---

## What "done" looks like
You can look at two lines of text and say if a company is easy to fake. And you can move a domain from weak to strong without breaking its own mail.
