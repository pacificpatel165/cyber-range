# Session 5 · Nmap scan types — Questions

Answer without looking, then click **Show … answers** under each level.

## Basic (recall + understanding)
1. In the SYN three-way handshake, what three packets are exchanged, and in what order?
2. A port replies to your `SYN` with `RST`. Is it open, closed, or filtered — and what does `RST` mean?
3. What is the difference between a port reported `closed` and one reported `filtered`?

<details><summary>Show Basic answers</summary>

1. `SYN` (client→server) → `SYN/ACK` (server→client) → `ACK` (client→server).
2. **Closed.** `RST` (reset) is the kernel saying "no service is listening on this port" — it actively refuses.
3. **closed** = the target actively refused (sent `RST`); something is reachable but nothing's listening. **filtered** = the target sent *nothing back* — a firewall silently dropped the probe, so nmap can't even tell if a service is there. Closed is an answer; filtered is silence.

</details>

## Mid (apply + analyse — scenario based)
1. Why does a `-sS` (SYN) scan need root / `NET_RAW`, while `-sT` (connect) does not?
2. You scan a host and most ports are `filtered` instead of `closed`. What does that tell you about the host, and why is it *harder* to scan?
3. Why is UDP scanning slow and ambiguous compared to TCP?

<details><summary>Show Mid answers</summary>

1. `-sS` **crafts raw packets** (a bare SYN) and reads replies below the OS's normal TCP stack, then injects a `RST` to abort — that requires raw-socket privilege (`NET_RAW`/root). `-sT` just asks the OS to `connect()` normally, which any user can do; nmap only watches whether the OS's connect succeeded.
2. There's a **firewall dropping packets silently** (default-deny) rather than the host refusing them. It's harder because nmap gets no reply to classify — it must wait for timeouts and retransmit, so scans are slower and noisier, and you can't distinguish "no service" from "blocked."
3. UDP is **connectionless** — there's no handshake. "Open" is inferred from *silence* (the service got the packet and didn't reply), "closed" only from an ICMP *port-unreachable*, which OSes **rate-limit**. So nmap must wait and retransmit to be sure, making it slow, and `open|filtered` is often the best it can say.

</details>

## Advanced (design + evaluate — architect level)
1. You're hardening a service you own. Which is the better default for ports that should be unreachable — reply with `RST` (closed) or drop silently (filtered)? Argue the trade-off.
2. A `-sS` scan is often called "stealthy." Against modern logging, is that still true? What actually detects a SYN scan today?

<details><summary>Show Advanced answers</summary>

1. **Drop silently (filtered)** is generally better for an attack-surface you want to hide: it gives a scanner *no information* and forces timeouts (slower recon), whereas `RST` confirms the host is alive and the port is reachable-but-closed. The trade-off: silent drops can break legitimate diagnostics (no "connection refused" for your own tools) and don't reduce load the way a fast `RST` does, and a host that drops everything can itself be fingerprinted as "heavily firewalled." Best practice: default-deny (drop) at the perimeter, with explicit allow-rules — the port is filtered to the world, open only to who needs it.
2. Mostly **not** anymore. "Stealth" came from an era when only *completed* connections were logged, so a half-open scan left no app-level trace. Today detection is **network-level**: an IDS/flow monitor sees the *pattern* — many SYNs to many ports from one source in a short window, mostly answered by RST — regardless of whether the handshake completed. SYN scanning avoids *application* logs but not *network* detection. True stealth now means slow, distributed, and low-and-slow timing (`-T0/1`), not the scan type.

</details>
