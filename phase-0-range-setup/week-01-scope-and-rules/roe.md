# Rules of Engagement — Cyber-Range

_My standing authorisation for this practice range. Read it before every sitting. Last reviewed: 2026-10-13._

## Who is authorised
Me (Prashant), on equipment I own, for the purpose of learning offensive security on my own systems and on platforms that publicly grant permission.

## In scope — I MAY test these
| Target | Why it's authorised |
| --- | --- |
| My own WSL2 + Docker lab (the `labs/` targets: DVWA, Juice Shop, etc.) | I own the host and deployed the targets myself |
| Metasploitable / VulnHub VMs in my VirtualBox, host-only network | Deliberately-vulnerable VMs I run locally |
| PortSwigger Web Security Academy (portswigger.net/web-security) | The vendor hosts these labs for exactly this purpose |
| TryHackMe / Hack The Box rooms I've started | The platform grants permission per room/machine |
| A domain / app I personally own and control | Mine to test |

## Out of scope — I will NEVER test these
- My employer's networks, systems, applications, or devices — even "just a scan," even from home.
- My Internet Service Provider (ISP), my home router's WAN side, or any device I don't own.
- Any public Internet Protocol (IP) address, website, or API that hasn't explicitly authorised me (no "I'll just try one request").
- Any bug-bounty target outside that program's written scope and rules.

## How I keep it safe
- Lab targets run on their own Docker network, with ports bound to `127.0.0.1` only. Nobody on my LAN (Local Area Network) or the internet can reach them. I prove it with `bash labs/range-check.sh`.
- The targets themselves **can** reach the internet, because the network is a normal bridge. I accept that risk for the stock training images. Week 3's deep dive shows a design with no way out.
- VMs run on a **host-only** network. I **snapshot** before each sitting.
- I don't store real credentials or real personal data in lab targets.
- If I'm ever unsure whether something is in scope, the answer is **no** until I have it in writing.

## Legal note (India)
Unauthorised access or damage to a computer system is an offence under the Information Technology Act, 2000 (notably Sections 43 and 66). Authorisation is the whole defence; this document is my record of it for my own systems, and the platforms above provide their own.

## If something goes wrong
If I accidentally touch something out of scope (e.g. a scan leaks onto the wrong interface), I stop immediately, note what happened, and fix the isolation before continuing.
