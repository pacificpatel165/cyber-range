# labs/

Reusable targets, the attacker box, and helpers. Stand these up once (Phase 0, Weeks 2–3) and reuse them across every phase.

| File | What it gives you |
| --- | --- |
| `attacker/` | The **Kali attacker container** (`cr-attacker`) — curated CLI toolbelt, built from `attacker/Dockerfile` |
| `docker-compose.range.yml` | The whole range: attacker + DVWA + OWASP Juice Shop on `cr_range_net` |
| `range-up.sh` / `range-down.sh` | Start (build) / stop the range and print how to reach everything |
| `lab-reset.sh` | Back to a clean start. Shows first, removes only with `--yes`, and keeps your files and scan results |
| `attack.sh` | Drop into the attacker box (`docker exec -it cr-attacker bash`) |
| `mystery-up.sh` / `mystery-down.sh` | Start / stop `cr-mystery`, the Week 11 exam target. It publishes no ports. `mystery/box.py` is a spoiler |
| `paper-trail/` | The Week 16 case: public material of an invented company. `case.py` is a spoiler |
| `range-check.sh` | Prove the targets are reachable from the host **and** bound to `127.0.0.1` only (not your LAN) |

Targets added in later phases (crAPI, Metasploitable) get their own files here when you reach them.

## How it fits together
One network, `cr_range_net` (a normal bridge). The attacker and both targets sit on it, so from inside `cr-attacker` the targets resolve **by name** — `nmap cr-dvwa`, `curl http://cr-juice:3000`. The targets' web ports are also published to `127.0.0.1` on the host so you can open them in a browser.

**Safety:** target web ports are published on `127.0.0.1` only — nothing on your LAN or your employer's network can reach them. That loopback binding is the Rules-of-Engagement guarantee. (The containers *can* reach the internet on this normal bridge — a minor risk for stock images; see Week 3's `05-deep-dive.md` for a true no-egress reverse-proxy variant.)
