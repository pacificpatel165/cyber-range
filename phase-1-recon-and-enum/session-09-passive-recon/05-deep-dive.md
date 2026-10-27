# Session 9 · Passive recon — Deep dive (optional · the "how and why" layer)

_For when you want the machinery underneath. This is the "so I can teach it" depth._

## The terrain: DNS is a distributed, mostly-public database
Passive recon works because the systems that make the internet *function* are, by design, **public lookups**. DNS is the big one — a hierarchical, delegated database that anyone can query:

```
.                      ← root servers (know the TLDs)
└─ com.                ← TLD nameservers (know who runs each .com)
   └─ example.com.     ← the target's authoritative nameservers (hold its records)
        ├─ A     93.184.x.x      (the host)
        ├─ MX    mail.example.com (where mail goes)
        ├─ NS    a.iana-servers.net (who's authoritative)
        └─ TXT   "v=spf1 ..."     (policy + verification)
```

When you `dig example.com A`, your resolver walks root → TLD → the domain's nameservers and returns the answer. Crucially, **you asked a *resolver*, not the target** — and resolvers are public infrastructure (your ISP's, or 1.1.1.1/8.8.8.8). That indirection is *why* DNS recon is passive: the target's own servers may never see your query at all (and even if the resolver forwards to them, you're invisible behind the resolver and cache). Contrast `dig AXFR @their-ns` — there you deliberately bypass the resolver and talk **straight to the target's nameserver**. Same tool, opposite side of the passive/active line, decided entirely by *whose server you queried*.

## Why Certificate Transparency leaks subdomains (the mechanism)
To get a TLS cert, a site proves control of a hostname to a Certificate Authority. Since 2018, browsers (Chrome) **require** that every cert be published to public, append-only **CT logs** — so the ecosystem can catch a CA mis-issuing `google.com` to an attacker. The side effect: the cert's **Subject Alternative Names** (every hostname it covers) are now public forever. So when an org gets a cert for `jira.internal.example.com`, that hostname is logged — and `crt.sh` (a searchable CT mirror) hands it to you. The org can't un-publish it. The only mitigation is to **not put distinct internal hostnames in public certs** — use a **wildcard** cert (`*.example.com`), which covers subdomains without naming them. (That's why wildcard-cert orgs leak far less via CT.)

## WHOIS — what's left after privacy redaction
WHOIS predates privacy law; since GDPR, registrant name/email/phone are usually **redacted** behind a privacy service. But the durable, un-redactable intel remains:
- **Nameservers** — reveal the DNS provider (self-hosted → more misconfig risk; Cloudflare/Route53 → managed).
- **Dates** — creation (age → maturity), expiry (a lapse → takeover risk).
- **Registrar + status codes** (`clientTransferProhibited` etc.) — operational hygiene signals.
- **Registrar abuse contact** — where a defender would report you (and where you'd responsibly disclose).

So "WHOIS is dead since GDPR" is wrong — the *contacts* are gone, the *infrastructure* story isn't.

## The passive→active boundary, precisely
The whole legal/stealth distinction reduces to **one question: did my packet reach something the target controls?**

| Action | Packet goes to | Side |
| --- | --- | --- |
| `whois` | the registrar's WHOIS server | passive |
| `dig X @1.1.1.1` | a public resolver | passive |
| `curl crt.sh` | a certificate-log mirror | passive |
| `theHarvester` | search engines, CT, public APIs | passive |
| `dig AXFR @their-ns` | **the target's nameserver** | **active** |
| `for s in ...; do dig $s.target; done` (brute) | resolvers, but *resolving their names* → may hit their NS; next step probes their hosts | **active-ish → active** |

Subdomain *brute-forcing* is the grey zone: the DNS queries may stay on resolvers, but the intent and the follow-up (probe each hit) are active — treat it as active and keep it in scope.

## The architect angle (your lane)
- **Your infrastructure has a public shadow.** Every managed device, every service you stand up, casts records into WHOIS/DNS/CT that you don't fully control. The defensive discipline is **footprint minimisation** — the same reason you'd keep a management plane off public DNS, use internal-only resolvers for internal hosts, and wildcard your certs. You can't stop enumeration of public data; you decide what's public.
- **TXT/SPF as a supply-chain map.** The SaaS you `include:` in SPF *is* your third-party dependency list, published to the world. Attackers read it to pick a pretext; architects should read their *own* to know their exposure. Same data, both chairs.

## AI/ML angle
- **Attack/automation (S10):** passive recon is the perfect pipeline front-end — structured sources (crt.sh JSON, `dig` output), no rate-limit/detection risk, and it **expands one domain into a worklist** of subdomains/IPs. A pipeline **diffs CT over time** ("new `vpn2.` cert appeared → new asset to assess") — continuous attack-surface monitoring is literally this, scheduled.
- **Defence/detection:** the blue-team mirror is **external attack-surface management (EASM)** — the same crt.sh/DNS/WHOIS feeds, ingested continuously, to alert on *your own* newly-exposed assets, expiring domains, or leaked internal hostnames. A model over CT-log streams flags anomalous issuance (both mis-issuance and shadow-IT subdomains). You're building the attacker's version of a tool the defender also runs.

## Go further (optional)
- Historical DNS/subdomains: try `theHarvester -d $TARGET -b crtsh,otx,hackertarget` to pull more passive sources, and compare.
- Read a raw CT entry: open `https://crt.sh/?q=example.com` in a browser and look at a cert's SAN list — see exactly where the subdomains come from.
- Reverse the lens: `dig -x <an-IP-you-found>` (reverse DNS/PTR) and WHOIS the IP (`whois <ip>`) to learn the hosting provider and netblock — pivoting from name to network, still passively.
