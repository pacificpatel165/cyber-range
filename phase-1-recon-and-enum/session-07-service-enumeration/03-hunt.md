# Session 7 · Service enumeration drill — Hunt (your turn)

Same funnel, you drive. Produce a **complete service profile** for one target with less hand-holding.

## The task
Pick **`cr-juice`** (the harder one — non-standard port, modern stack) and build its full profile, the way Part C did for `cr-dvwa`. Prove you can get from "an IP" to "a documented service."

## Success criteria
- [ ] Find **all** open ports on `cr-juice` (not just the default 1000). How many, and which?
- [ ] Version-confirm each port with `-sV`. What does `3000` resolve to once probed, and why was it `ppp` before?
- [ ] Fingerprint the stack with `whatweb`. Name three technologies it reports, and say how they differ from DVWA's Apache/PHP.
- [ ] Read the raw headers with `curl -I`. Does Juice Shop send a `Server:` banner? A `X-Powered-By:`? What does the *absence* tell you?
- [ ] Write the profile block (ports / service / stack / methods / interesting / headers) into `notes.md`.

## Hints

<details><summary>Hint 1 — the funnel, applied to cr-juice</summary>

```bash
nmap -p- cr-juice                 # all ports → find 3000 (shows as 'ppp')
nmap -sV -p 3000 cr-juice         # probe it → 'http Node.js Express'
whatweb http://cr-juice:3000/     # tech fingerprint
curl -I http://cr-juice:3000/     # raw headers
```
Remember: without `-sV`, the HTTP scripts won't even run on 3000 — that's the S6 lesson.

</details>

<details><summary>Hint 2 — reading the Node/Express difference</summary>

Apache *tells* you its version in `Server:`; Express often sends **no `Server:` header at all**, and modern apps may strip `X-Powered-By`. Less chatter isn't "nothing to find" — it's a **different, better-hardened default**, and itself a fingerprint (lean headers ≈ Node/JS, verbose `Server: Apache/x.y.z (distro)` ≈ classic LAMP).

</details>

<details><summary>Answer check</summary>

- **Ports:** `3000/tcp` only (the one app port published in the container). `-p-` confirms nothing hides elsewhere.
- **`3000` = `ppp` → `http`:** without `-sV`, nmap names the port from its `nmap-services` table, where `3000` defaults to `ppp`; `-sV` actively probes and corrects it to `http` (Node.js Express). The HTTP NSE scripts only fire once it's known-HTTP.
- **whatweb:** typically `HTML5`, `JavaScript`, and an Express/Angular hint — a **Node/JS SPA**, versus DVWA's `Apache[2.4.25]` + `PHP` **LAMP** stack. (Exact tokens vary by version — record what *you* get.)
- **Headers:** Juice Shop usually sends **no `Server:`** and a lean header set (it may add its own quirky headers like `X-Recruiting`). The absence says "modern framework, minimal advertising" — the opposite of DVWA's version leak.
- **Profile:** a clean block with ports, service, stack, methods, interesting paths, header posture.

</details>

> **The lesson:** the *same funnel* profiles two completely different stacks, and the differences (port location, banner verbosity, header posture, discoverable paths) are the fingerprint that decides your next move. You're now doing structured recon, not just running tools.
