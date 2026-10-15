# Session 6 · Nmap Scripting Engine — Hunt (your turn)

Same tooling, new target, less hand-holding. Work it out, then check against the hints.

## The task
From `cr-attacker`, use NSE to turn `cr-juice` from "a port is open" into a **described service** — and notice how a modern Node app answers differently from DVWA's Apache.

> **Reminder from S5:** Juice Shop's web app listens on **`3000`**, not `80`. Use **`-p 3000`** throughout.

## Success criteria
- [ ] Run the **default** scripts (`-sC`) against `cr-juice:3000`. What does `http-title` say, and how does `http-server-header` differ from DVWA's Apache banner?
- [ ] Run `http-headers` and `http-methods` on `3000`. Which allowed methods and which interesting/custom headers come back?
- [ ] Run `http-security-headers` on both `cr-dvwa:80` and `cr-juice:3000`. Which target is missing more, and what would you fix first?
- [ ] Before running `http-enum` against `3000`, check its **category** with `--script-help`. Is it `safe`? Run it and compare the paths it finds to DVWA's.

## Hints

<details><summary>Hint 1 — point NSE at the right port</summary>

```bash
nmap -sV -sC -p 3000 cr-juice            # version + default scripts on the app port
nmap -p 3000 --script http-headers,http-methods,http-title cr-juice
```
If you forget `-p 3000` and let it default, the top-1000 still includes 3000 — but naming the port keeps the scripts focused and fast.

</details>

<details><summary>Hint 2 — compare the two servers</summary>

```bash
nmap -p 80   --script http-server-header,http-security-headers cr-dvwa
nmap -p 3000 --script http-server-header,http-security-headers cr-juice
```
Apache advertises a version string by default; a Node/Express app often returns a different (sometimes custom) `X-...` header set. The *shape* of the headers is a fingerprint of the stack.

</details>

<details><summary>Answer check</summary>

- **`-sC` on 3000:** `http-title` returns the Juice Shop app title (the SPA's `<title>`); `http-server-header` is **not** Apache — it reflects the Node stack (often no version, or a framework header), which is already a hardening difference from DVWA.
- **Methods/headers:** `http-methods` typically shows `GET, POST` (a REST/SPA app), and `http-headers` may surface custom `X-` headers specific to Juice Shop (these vary by version — read what *you* get rather than trusting a fixed list).
- **`http-security-headers`:** both are deliberately weak (they're vulnerable apps), but note *which* headers each sets vs omits — that comparison is exactly the triage a real assessment produces.
- **`http-enum` category:** `--script-help http-enum` shows `discovery, intrusive` — not `safe`. It's fine here because `cr-juice` is yours; the paths it finds on a SPA differ from DVWA's classic folders because the app is served by JavaScript, not a directory tree.

</details>

> **The lesson:** the *same* scripts describe two very different stacks, and the differences (banner verbosity, header set, discoverable paths) are the fingerprint you'd record in a recon report. You're no longer scanning ports — you're profiling services.
