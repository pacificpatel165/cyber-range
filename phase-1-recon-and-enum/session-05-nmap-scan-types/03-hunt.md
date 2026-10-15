# Session 5 · Nmap scan types — Hunt (your turn)

Same mechanics, new target, less hand-holding. Work it out, then check against the hints.

## The task
From `cr-attacker`, characterise **`cr-juice`** the way you just did `cr-dvwa`, and prove you understand the handshake.

## Success criteria
- [ ] Which TCP port is open on `cr-juice`, and what service/version?
- [ ] Capture the `-sS` scan of that port with `tshark` and identify the **exact packet** where nmap aborts the handshake.
- [ ] Run `-sS` and `-sT` against the same port — what differs in the captured packets, and why?
- [ ] Scan all 65535 ports of `cr-juice` (`-p-`). How long vs the default 1000? Why?

<details><summary>Hint 1 — find the port</summary>

**Juice Shop's web app listens on `3000`** (not `80` like DVWA) — a non-standard, high port. So throughout this hunt, use **`-p 3000`** when you want to target it directly. Confirm it for yourself first:
```bash
nmap -sV cr-juice            # default top-1000 — DOES include 3000, so it'll show up
nmap -sV -p- cr-juice        # all 65535 — slower, but proves nothing hides elsewhere
```
The default top-1000 happens to include 3000, so `nmap -sV cr-juice` catches it; `-p-` is how you'd *prove* there's nothing on an odd high port the top-1000 missed. Lesson: the default scan is a convenience, not a guarantee.

</details>

<details><summary>Hint 2 — catch the abort packet</summary>

```bash
# shell 1
tshark -i eth0 -f "host cr-juice and tcp port 3000" -c 10 2>/dev/null
# shell 2
nmap -sS -p 3000 cr-juice
```
The abort is the packet **your** box sends *after* receiving `SYN, ACK`. Look for the `RST` flag on the outbound packet — that's nmap choosing not to finish.

</details>

<details><summary>Answer check</summary>

- **Port:** `3000/tcp open http` — Node.js / Juice Shop (nmap may label it generically; `-sV` helps).
- **The abort packet:** after `SYN → SYN,ACK`, your box sends **`RST`** instead of the final `ACK`. That third packet *is* the "half-open" — nmap learned "open" from the SYN/ACK and refused to complete.
- **`-sS` vs `-sT`:** `-sS` ends with your `RST` (handshake never completes); `-sT` sends the final **`ACK`** (handshake completes, session established, then torn down). `-sT` is more likely to be logged by the app because the connection actually reached it.
- **`-p-` timing:** scanning 65535 ports takes far longer than 1000 because it's ~65× the probes. Worth it when a service hides on a high/odd port (like Juice Shop's 3000) — the default top-1000 can miss real services, which is a classic way targets stay unnoticed.

</details>

> **The lesson:** you can now *see* the difference between scan types instead of memorising flags — and you know the default 1000-port scan is a convenience, not a guarantee. "Did you scan all ports?" is a real question in every engagement.
