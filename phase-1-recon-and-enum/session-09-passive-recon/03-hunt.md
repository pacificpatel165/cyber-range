# Session 9 · Passive recon — Hunt (your turn)

You drive. Build a passive footprint of a domain **you're authorised to recon** — your own, or a public bug-bounty scope — and keep it strictly passive.

## The task
Pick an authorised `$TARGET` and assemble its public footprint from third-party records only. If you have no domain of your own, use `iana.org` for the mechanics (reading its public records is passive and harmless) — but note you won't find much to act on.

## Success criteria
- [ ] From **WHOIS**: who runs the DNS (nameservers), and when does the domain expire?
- [ ] From **DNS**: the `A`, `MX`, and `TXT` records — and from `TXT`, name one third-party SaaS the org uses.
- [ ] From **Certificate Transparency** (`crt.sh`): how many unique subdomains, and is any *internal-sounding* (`dev`, `staging`, `vpn`, `jira`)?
- [ ] Cross-check with **theHarvester** — did it find any subdomain crt.sh missed (or vice-versa)?
- [ ] State clearly: which of your commands were **passive**, and would an **AXFR** attempt be in scope for this target?

## Hints

<details><summary>Hint 1 — the passive chain, end to end</summary>

```bash
export TARGET=<your-authorised-domain>
whois $TARGET | grep -Ei 'name server|expir'
for t in A MX TXT NS; do echo "== $t =="; dig +short $TARGET $t; done
curl -s "https://crt.sh/?q=%25.$TARGET&output=json" | jq -r '.[].name_value' | sed 's/\*\.//g' | sort -u
theHarvester -d $TARGET -b crtsh,duckduckgo
```
Everything here reads a third party — none of it touches `$TARGET`.

</details>

<details><summary>Hint 2 — reading the TXT goldmine</summary>

`TXT` records carry SPF (`v=spf1 include:...`) and verification tokens. Each `include:` or `*-site-verification` names a service the org trusts:
```bash
dig +short $TARGET TXT | tr ';' '\n' | grep -Ei 'include:|verification|=v'
```
`include:_spf.google.com` → Google Workspace mail; `include:amazonses.com` → AWS SES; `atlassian-domain-verification` → Jira/Confluence. You've enumerated their SaaS stack without a single request to them.

</details>

<details><summary>Answer check</summary>

- **WHOIS:** the **Name Server** lines name their DNS host (self-managed vs Cloudflare/AWS/etc.); expiry is in the `Registry Expiry Date` line. Contacts are often privacy-redacted now — the NS + dates are the durable intel.
- **DNS:** `A` = hosting IP; `MX` = mail provider (the hostname usually gives it away — `aspmx.l.google.com` = Google); `TXT` = SPF + verification → names the SaaS.
- **crt.sh:** a real org returns dozens of unique names; internal-sounding ones (`dev.`, `vpn.`, `jira.`) are the prizes — they reveal non-public infrastructure the org forgot leaks into public certs. (Fix: wildcard certs so individual hostnames don't appear.)
- **theHarvester vs crt.sh:** they overlap but each catches a few the other misses (different sources) — which is exactly why you cross-check, same "layer the tools" habit as S7.
- **Passive vs active:** WHOIS, `dig` to public resolvers, crt.sh, theHarvester = **passive**. An **AXFR** (`dig AXFR` against their NS) is **active** — only in scope if your authorisation explicitly covers their DNS infrastructure.

</details>

> **The lesson:** you built a real map of a target — hosting, mail, SaaS, subdomains, internal hostnames — and the target never saw you. Passive recon is the quiet, legal homework that makes every later (noisy) step precise. Knowing exactly where "passive" ends is what keeps it legal.
