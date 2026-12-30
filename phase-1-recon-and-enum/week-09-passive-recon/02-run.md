# Week 9 · Passive recon / DNS / subdomains — Run (the mission)

> **Scope:** passive queries read **third-party** public records — safe against any domain. Mechanics use IANA's `example.com` / `iana.org`. Where you see `$TARGET`, set it to a domain **you own or are authorised to test**:
> ```bash
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-up.sh    # rebuilds cr-attacker with this week's new tools (whois, theHarvester)
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/attack.sh      # into cr-attacker (it has internet egress)
> export TARGET=example.com    # ← change to YOUR authorised domain for real footprint
> ```
> No target in your isolated range has a public footprint, so `cr-dvwa`/`cr-juice` are *not* used this week. **Never** run the active steps (Part C) outside your ROE.

---

## Contents

- [Part A — set up the recon toolbelt (~8 min)](#part-a--set-up-the-recon-toolbelt-8-min)
  - [A1. Confirm the passive-recon toolbelt (~5 min)](#a1-confirm-the-passive-recon-toolbelt-5-min)
  - [A2. Confirm egress (passive recon needs the internet, not the range) (~3 min)](#a2-confirm-egress-passive-recon-needs-the-internet-not-the-range-3-min)
- [Part B — passive: read the public record (~22 min)](#part-b--passive-read-the-public-record-22-min)
  - [B1. WHOIS — who owns it, and the nameservers (~5 min)](#b1-whois--who-owns-it-and-the-nameservers-5-min)
  - [B2. DNS record types — resolve the surface with `dig` (~8 min)](#b2-dns-record-types--resolve-the-surface-with-dig-8-min)
  - [B3. Subdomains from Certificate Transparency — the best passive source (~9 min)](#b3-subdomains-from-certificate-transparency--the-best-passive-source-9-min)
- [Part C — the active line, and the defender's view (~10 min)](#part-c--the-active-line-and-the-defenders-view-10-min)
  - [C1. Zone transfer (AXFR) — *attempt* it to learn why it's active (~5 min)](#c1-zone-transfer-axfr--attempt-it-to-learn-why-its-active-5-min)
  - [C2. The defender's view — passive recon is (almost) invisible (~5 min)](#c2-the-defenders-view--passive-recon-is-almost-invisible-5-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 30 seconds), then type it yourself**

![Terminal replay. Week 9: passive, then one step too far](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A — set up the recon toolbelt (~8 min)

### A1. Confirm the passive-recon toolbelt (~5 min)
The `range-up.sh` you ran above rebuilt `cr-attacker` from the updated `labs/attacker/Dockerfile`, which now bakes in **`whois`** and **`theHarvester`** (your box already had `dig`/`host` via `dnsutils`, plus `curl`/`jq`). Confirm them:
```bash
which dig whois theHarvester curl jq      # expect a path for each
```
> ✅ **You should see** paths for all five. **⚠️ Note the capital H:** the command is **`theHarvester`** — the lowercase `theharvester` is a *deprecated* Kali alias (it just prints a nag and does nothing useful). The apt package is named `theharvester` (lowercase, in the Dockerfile) but the binary it installs is `theHarvester`. (Part B's `crt.sh` steps need only `curl`+`jq`, so you can start those even if the rebuild is still running.)

### A2. Confirm egress (passive recon needs the internet, not the range) (~3 min)
```bash
curl -s -o /dev/null -w '%{http_code}\n' https://crt.sh/     # expect 200
dig +short example.com                                        # expect an IP
```
> ✅ **You should see** `200` and at least one IP address (which one changes over time). If these fail, your attacker box has no egress — passive recon can't run from an air-gapped box; check the range's network.

---

## Part B — passive: read the public record (~22 min)

### B1. WHOIS — who owns it, and the nameservers (~5 min)
```bash
whois $TARGET | grep -Ei 'registrar|registrant|creation|expir|name server|status' | head -30
```
> ✅ **You should see** the registrar, creation/expiry dates, status, and **Name Server** lines. Why it matters: the nameservers tell you **who runs their DNS** (self-hosted vs Cloudflare/AWS) — which shapes everything next. (Many domains now show redacted/privacy contacts — the *nameservers and dates* are the durable intel.)

### B2. DNS record types — resolve the surface with `dig` (~8 min)
Each record type reveals a different piece. Run them against `$TARGET`:
```bash
dig +short $TARGET A          # IPv4 address(es) — where it's hosted
dig +short $TARGET AAAA       # IPv6
dig +short $TARGET NS         # nameservers (authoritative DNS)
dig +short $TARGET MX         # mail servers — reveals mail provider (Google/O365/self)
dig +short $TARGET TXT        # SPF/DKIM/verification — leaks SaaS the org uses
```
> ✅ **You should see** different answers per type — read them as a profile:

| Record | Reveals | What an attacker infers |
| --- | --- | --- |
| `A`/`AAAA` | hosting IP(s) | cloud vs on-prem; the IP to (later, in scope) scan |
| `NS` | DNS provider | self-managed DNS = more likely misconfig (e.g. AXFR) |
| `MX` | mail provider | `google`/`outlook` = phishing/login target choice |
| `TXT` | SPF + verification tokens | `include:_spf.salesforce.com`, `google-site-verification` → the SaaS they use |

`TXT` is the quiet goldmine — verification tokens enumerate a company's third-party services without asking anyone.

### B3. Subdomains from Certificate Transparency — the best passive source (~9 min)
Every public TLS certificate is logged in **CT logs** (so browsers can detect mis-issuance). Those logs are public and **list the subdomains** the certs were issued for — handing you subdomains **without touching the target's DNS**:
```bash
curl -s "https://crt.sh/?q=%25.$TARGET&output=json" \
  | jq -r '.[].name_value' | sed 's/\*\.//g' | sort -u
```
> ✅ **You should see** a de-duplicated list of subdomains (`www`, `mail`, `dev`, `vpn`, `api`…). On `example.com` it's sparse; on a real org you'll get **dozens** — including internal-sounding ones (`jira.`, `staging.`, `vpn.`) that reveal structure. **This is passive** — you queried crt.sh (a third party), never the target. (`%25` is URL-encoded `%`, the SQL wildcard crt.sh uses for "any subdomain of".)

> **theHarvester** aggregates several passive sources at once (CT, search engines, DNS):
> ```bash
> theHarvester -d $TARGET -b crtsh,duckduckgo,bing
> ```
> Same idea, more sources, one command — a good cross-check against your `crt.sh` list.

---

## Part C — the active line, and the defender's view (~10 min)

### C1. Zone transfer (AXFR) — *attempt* it to learn why it's active (~5 min)
A DNS **zone transfer** asks a nameserver to dump its **entire zone** (every record/subdomain) in one go. It's gold when it works — and it's **active**, because you're querying *the target's own* nameserver directly:
```bash
# get a nameserver, then ASK IT to hand over the whole zone:
NS=$(dig +short $TARGET NS | head -1)
dig AXFR $TARGET @$NS
```
> ✅ **You should see** (almost always) `Transfer failed.` / `REFUSED` — a correctly configured server **denies** AXFR to strangers. **Why this matters both ways:** as an attacker, a *successful* AXFR is a jackpot (the whole zone, no guessing) and a classic misconfig to check *within scope*; as a defender, AXFR must be restricted to your secondary nameservers only. Note the shift: B3 (crt.sh) never touched the target; C1 queries *their* NS — that's the passive→active boundary, in two commands.

### C2. The defender's view — passive recon is (almost) invisible (~5 min)
Flip perspective: for **Part B**, the target saw **nothing** — WHOIS hit a registrar, `dig` hit public resolvers, crt.sh hit a log. No request reached the target, so there's nothing in their logs to detect. That's the *point* of passive recon and why it's step one of a real engagement.
> ✅ **You should see / note:** write one line in `notes.md` — "passive recon leaves no trace on the target (reads third-party records); the defence isn't detection, it's **reducing public footprint** — privacy-protected WHOIS, no internal hostnames in public certs (use a wildcard cert), restrict AXFR, strip revealing TXT records. You can't stop someone reading public data — only publish less of it."

---

## What "done" looks like
You can profile a domain's internet footprint **without touching it**: read its WHOIS and DNS record types, pull its subdomains from certificate transparency, aggregate with theHarvester — and you can state exactly where the **passive→active line** sits (crt.sh vs AXFR) and why passive recon is invisible to the target. You now do the *quiet* homework that precedes every noisy week you've done so far. Next (W10) you'll **automate** this whole recon chain into a repeatable script — the Phase 1 deliverable.
