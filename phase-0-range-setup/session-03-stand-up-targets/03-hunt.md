# Session 3 · Stand up the practice targets — Hunt (your turn)

No attacks yet — this is reconnaissance of your own range, so you know the terrain before Phase 1. Less hand-holding on purpose.

## The task
Without any tools beyond your browser and `curl`, answer these about your two targets:

## Success criteria
- [ ] What web server / framework does each target report? (Hint: response headers.)
- [ ] How many distinct vulnerability categories does DVWA's menu list?
- [ ] Find three challenge names in the Juice Shop scoreboard rated 1-star (easiest).
- [ ] What port is each bound to, and on which interface — could a machine on your LAN reach them?

<details><summary>Hint 1 — reading headers</summary>

```bash
curl -sI http://127.0.0.1:8080/ | head
curl -sI http://127.0.0.1:3000/ | head
```
Look at `Server:`, `X-Powered-By:`, and any framework giveaways.

</details>

<details><summary>Hint 2 — the interface question</summary>

Your compose file published ports as `127.0.0.1:8080:80`. Compare that to publishing `8080:80` (which binds `0.0.0.0`). Which one is reachable from another machine on your network?

```bash
ss -tlnp | grep -E '8080|3000'
```
Look at the local address column — `127.0.0.1` vs `0.0.0.0`.

</details>

<details><summary>Answer check</summary>

- DVWA: `Server: Apache`, `X-Powered-By: PHP` — a PHP/Apache app.
- Juice Shop: Node.js/Express; headers are sparser (it's a single-page app served by Node).
- DVWA lists ~13 categories (Brute Force, Command Injection, CSRF, File Inclusion, File Upload, Insecure CAPTCHA, SQL Injection, SQL Injection (Blind), Weak Session IDs, XSS variants, …).
- Both bound to `127.0.0.1` → **not** reachable from your LAN. That's deliberate: `127.0.0.1:PORT` binds localhost only. If you'd used `PORT:PORT`, Docker binds `0.0.0.0` and your whole network could reach the vulnerable app — which would violate your ROE. This is why the compose file pins `127.0.0.1`.

</details>

> **The lesson in this hunt:** before you attack a target you *characterise* it — server, framework, surface, exposure. That instinct is the whole of Phase 1, and you just did it by hand on a safe target.
