# Week 14 · Mail in your name: Deep dive (optional)

## A mail has two senders
```
MAIL FROM:<bounce@newsletter.example>      the envelope. SPF checks this one
DATA
From: "The Shop" <news@shop.example>       the letter. You see this one
DKIM-Signature: d=shop.example; s=key1; ...
Subject: ...
```
SPF checks the **envelope**. People read the **letter**. This gap is the reason why SPF alone never stopped phishing, and why DMARC was made.

## How DKIM finds the key
The signature says `d=shop.example; s=key1`. The receiver asks DNS for:
```
key1._domainkey.shop.example   TXT   "v=DKIM1; k=rsa; p=MIIB..."
```
That is the public key. The private key stays on the mail server. `key1` is the **selector**. It lets a company have many keys, one for each service, and change them one by one. You cannot guess the selector from outside, so `mail_check.py` says "not checked" and not "missing".

**Try it** with a mail from Part C. Find `s=` and `d=` in its `DKIM-Signature`, then in Kali:
```bash
dig +short TXT <selector>._domainkey.<domain>
```

## Alignment, strict and relaxed
Relaxed is the default: `mail.shop.example` is good enough for `shop.example`. Strict (`adkim=s`, `aspf=s`) wants exactly the same name.

To know where the organisation's own name ends, receivers used a public list of endings. The new standard walks up the DNS tree and looks for a DMARC record on the way.

## What a report looks like
The daily summary is XML (Extensible Markup Language), often zipped:
```xml
<record><row>
  <source_ip>192.0.2.15</source_ip><count>412</count>
  <policy_evaluated><disposition>reject</disposition><dkim>fail</dkim><spf>fail</spf></policy_evaluated>
</row></record>
```
Somebody at 192.0.2.15 sent 412 mails in your name, and they were refused. This is free threat data about yourself. You could load it into Elasticsearch, and alert on any new address with a high count.

## The architect's view
- **Parked domains first.** They send no mail, so `reject` cannot break anything, and attackers like them.
- **One owner for DNS.** Most mail trouble is an old `include` that nobody dares to remove.
- **Buy it or watch it.** For look-alike names, a company can buy the closest few and watch the certificate log (Week 9) for the others.

## Where AI fits
A model can explain a long DMARC report in plain words. Check its numbers with a script, because counting is not what it is good at.
