# labs/

Reusable targets and helpers. Stand these up once (Phase 0, Session 3) and reuse them across every web phase.

| File | What it gives you |
| --- | --- |
| `docker-compose.range.yml` | DVWA + OWASP Juice Shop on an isolated network, ports bound to `127.0.0.1` only |
| `range-up.sh` / `range-down.sh` | Start / stop the targets and print the URLs |
| `range-check.sh` | Prove the targets are reachable from the host **and** isolated (no internet from inside) |

Targets added in later phases (crAPI, Metasploitable) get their own files here when you reach them.

**Safety:** containers run on `range_net` with `internal: true` — they have no route to the internet. Ports are published on `127.0.0.1` only, so nothing is exposed to your LAN or your employer's network.
