# Session 9 · Passive recon — Questions

Answer from memory first, then open each level.

## Basic

<details><summary>1. What makes recon "passive," and why does that matter legally?</summary>

Passive recon gathers information **without sending any request to the target** — you read records that **third parties** publish (registrars, public DNS resolvers, certificate logs, search engines). It matters because you never touch the target's systems, so there's nothing for them to log and (for reading public records) nothing unlawful — it's the safe, quiet first phase before any active step.
</details>

<details><summary>2. Name three DNS record types and what each reveals.</summary>

`A`/`AAAA` → the host's IP address (where it's hosted); `NS` → the authoritative nameservers (who runs its DNS); `MX` → the mail servers (which mail provider); `TXT` → SPF/verification data (which SaaS the org uses). Any three with their meaning.
</details>

<details><summary>3. What is Certificate Transparency (crt.sh), and why is it a gift to an attacker?</summary>

CT is a public, append-only log of **every TLS certificate issued**, so browsers/CAs can detect mis-issuance. Because certs list the hostnames they cover, the logs **leak an organisation's subdomains** — including internal-sounding ones — and you read them from crt.sh **without ever querying the target's DNS**. It's the single best passive subdomain source.
</details>

## Mid

<details><summary>4. Draw the line: which of whois / dig-to-a-public-resolver / crt.sh / AXFR / subdomain brute-force are passive, and which are active?</summary>

**Passive** (reads third-party records, no packet to the target): `whois`, `dig` against a **public** resolver, `crt.sh`, `theHarvester`. **Active** (touches the target's infrastructure): **AXFR** (you query *their* nameserver for the whole zone) and **subdomain brute-force** (you resolve-and-probe names, hitting their DNS/servers). The test is simply: *did my packet reach something the target controls?*
</details>

<details><summary>5. Why are TXT records called a "goldmine," with an example.</summary>

`TXT` holds SPF `include:` entries and third-party verification tokens, each of which **names a service the organisation uses** — enumerating their SaaS stack with zero contact. E.g. `include:_spf.google.com` → Google Workspace; `include:amazonses.com` → AWS SES; `atlassian-domain-verification=…` → they run Jira/Confluence. That tells you where to aim phishing or credential attacks later.
</details>

<details><summary>6. A zone transfer (AXFR) would hand you the entire zone at once. Why can't you usually just take it, and when is trying it acceptable?</summary>

Because a correctly configured nameserver **restricts AXFR to its authorised secondary servers** and returns `REFUSED`/`Transfer failed` to everyone else — it's a known misconfiguration, not a default-open feature. Trying it is acceptable only **within an authorised scope** (your own domain or an engagement that covers their DNS), because the request goes *to the target's nameserver* — that's active, not passive.
</details>

## Advanced

<details><summary>7. Passive recon leaves no trace on the target. So how does an organisation defend against it?</summary>

You can't detect reading of public records, so defence is **reducing the public footprint**: privacy-protected WHOIS; **wildcard certificates** so individual internal hostnames don't appear in CT logs; split-horizon/internal-only DNS for non-public hosts; minimal/stripped `TXT` records; restricting AXFR to secondaries; and monitoring CT logs for unexpected certs (mis-issuance *and* leaked subdomains). The posture is "publish less and watch what's published," not "block the scan."
</details>

<details><summary>8. crt.sh gives historical subdomains too — why is a subdomain from a cert issued 2 years ago still useful?</summary>

CT is append-only, so it shows hostnames that may be **retired from public DNS but still alive** — forgotten `staging.`, `old.`, `vpn-test.` hosts that the org stopped linking but never decommissioned. Those are prime targets: unmaintained, unpatched, and off the main inventory. Historical data also reveals **naming conventions** (`app1`, `app2`, `db-prod`) you can reason about. A current DNS lookup would miss all of it.
</details>

<details><summary>9. Tie it to automation (S10): why does passive recon belong at the *front* of an automated recon pipeline?</summary>

Passive recon is **cheap, safe, and broadens scope**: from one domain it yields IPs, subdomains, mail/SaaS providers — the full list of things to *then* enumerate actively. In a pipeline it runs first (no rate-limit/detection risk), produces the **target list** (subdomains/IPs) that feeds the active stages, and because every source is structured (crt.sh JSON, dig output) it's trivially parsed and **diffed over time** ("a new subdomain appeared this week"). It turns "a domain" into "a scoped worklist" before a single active packet is sent.
</details>

> Score yourself: Basic = you know the sources and record types. Mid = you can place the passive/active line and read TXT/AXFR correctly. Advanced = you understand the defence, historical value, and pipeline role.
