# Session 3 · Stand up the practice targets — Notes

> Your space. Claude never touches anything under **My capture**.

## My capture
<!-- Your own notes. Paste your 'docker ps' image-version line here. -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `bash range-up.sh` / `range-down.sh` | start / stop DVWA + Juice Shop | run with `bash` (exec bit stripped on Windows sync) |
| `bash range-check.sh` | reachability + loopback-bind proof | network is named **`cr_range_net`** (pinned via `name:` in compose + project `name: cyber-range`) — not the auto `labs_range_net` |
| `range-check.sh` HTTP codes | DVWA = **302**, Juice = **200** | DVWA `/` redirects to `login.php` (302) when not logged in — normal; `200/301/302` all = reachable, only `000` = down |
| DVWA first run / after `down` | login admin/password → **Create/Reset Database** | DVWA's MariaDB lives *inside* the container with **no volume**, so `docker compose down` wipes the DB → recreate each time. (`stop`/`start`, or adding a named volume, would persist it.) |
| DVWA security level | DVWA Security → Low to start | raise to Medium/High in Phase 5 |
| Installing tools in DVWA | `apt-get install` inside cr-dvwa | DVWA = Debian 9 "stretch" (EOL) → apt **404s** (repos at archive.debian.org) even with internet; and under the proxy/internal design apt fails at **DNS** (no egress). Don't install into the target — use the attacker box (`bash attack.sh`: ip/ping/nmap). |
| Proxy stack vs normal range | `docker-compose.proxy.yml` ↔ `docker-compose.range.yml` | both define cr-dvwa/cr-juice + project `cyber-range` → run ONE at a time; `down` one before `up` the other. Teardown: `docker compose -f docker-compose.proxy.yml down` |
| Juice Shop scoreboard | `/#/score-board` | hidden by design — finding it is challenge #1 |
