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
| Juice Shop scoreboard | `/#/score-board` | hidden by design — finding it is challenge #1 |
