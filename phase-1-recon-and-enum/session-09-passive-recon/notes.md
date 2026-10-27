# Session 9 · Passive recon — Notes

> Your space is **My capture** below — Claude never touches it. Send Claude your run output and it'll format a footprint block here.

## My capture
<!-- Your own notes, the footprint you built, the TARGET you used. -->

### Footprint: <your TARGET>
<!-- WHOIS (NS, dates) / A / MX / TXT (SaaS) / subdomains (crt.sh) / internal-sounding ones / passive-vs-active -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `whois $TARGET` | registration: registrar, dates, **nameservers** | contacts are usually GDPR-redacted; **NS + dates** are the real intel |
| `dig +short $TARGET A/AAAA/NS/MX/TXT` | resolve record types via a **public resolver** | passive — you queried a resolver, not the target |
| `dig +short $TARGET TXT \| grep include:` | SPF + verification tokens | **goldmine** — each `include:`/`*-verification` names a SaaS the org uses |
| `curl -s "https://crt.sh/?q=%25.$TARGET&output=json" \| jq -r '.[].name_value' \| sed 's/\*\.//g' \| sort -u` | subdomains from **Certificate Transparency** | best passive subdomain source; `%25` = URL-encoded `%` (wildcard) |
| `theHarvester -d $TARGET -b crtsh,duckduckgo,bing` | aggregate OSINT (subdomains, emails, hosts) | cross-check vs crt.sh; each source catches a few others miss |
| `dig AXFR $TARGET @<their-NS>` | **zone transfer** — asks their NS for the whole zone | **ACTIVE** (hits their nameserver); usually `REFUSED`; only in scope |
| `dig -x <IP>` / `whois <IP>` | reverse DNS + IP ownership | pivot name→network, still passive |
| tools | `whois`, `theHarvester` added to attacker Dockerfile | rebuild: `range-up.sh` (`up -d --build`); `dig`/`curl`/`jq` were already there |

## Takeaways
- **Passive = read third-party records, never touch the target.** WHOIS, `dig` to a public resolver, crt.sh, theHarvester — the target's logs show nothing.
- **The passive→active line is one question:** *did my packet reach something the target controls?* `dig AXFR @their-ns` crosses it; `curl crt.sh` doesn't.
- **Certificate Transparency is the best subdomain source** — public cert logs leak hostnames (incl. internal-sounding ones) the org can't un-publish. Wildcard certs are the fix.
- **TXT/SPF maps their SaaS stack** for free (`include:` + verification tokens) — supply chain, published to the world.
- **AXFR** is a jackpot when it works (whole zone, no guessing) and a classic misconfig — but it's active, so scope only.
- **Defence = reduce footprint, not detect the scan.** You can't see someone reading public data; you can publish less (privacy WHOIS, wildcard certs, internal DNS, minimal TXT, restricted AXFR).
- **It's the pipeline front-end (S10):** cheap, safe, and turns one domain into a worklist of subdomains/IPs to enumerate actively next.
