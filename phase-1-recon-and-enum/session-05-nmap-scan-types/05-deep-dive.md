# Session 5 · Nmap scan types — Deep dive (optional · the "how and why" layer)

_For when you want the mechanism underneath. This is the "so I can teach it" depth._

## The three-way handshake, flag by flag
TCP is a **stateful** protocol built on 6 control flags in the header; scanning is entirely about which flags you set and which you get back.

```
   Client (you)                         Server (target:80)
        |  ---- SYN (seq=x) ---------------->  |   "I want to talk; my seq starts at x"
        |  <--- SYN,ACK (seq=y, ack=x+1) ---   |   "OK; my seq is y, I acknowledge x+1"
        |  ---- ACK (ack=y+1) -------------->  |   "acknowledged; connection ESTABLISHED"
```

- **SYN** = synchronise sequence numbers (open a connection).
- **ACK** = acknowledge received data/sequence.
- **RST** = reset — "tear this down / nothing here." A kernel sends RST when a SYN arrives for a port with **no listener**.
- **FIN** = graceful close (the normal end of a finished conversation).

A port scanner is a program that **plays only the opening moves** and classifies the target by its reflex reply.

## What each scan type actually does on the wire

**`-sS` (SYN / half-open):**
```
you → SYN → target
target → SYN,ACK → you      (port OPEN)         ... or ... target → RST → you  (port CLOSED)
you → RST → target          (abort: never send the final ACK)
```
nmap builds the SYN packet **itself** (raw socket) and reads the raw reply, bypassing the OS's TCP state machine. When it sees SYN/ACK it already knows "open," so it immediately sends `RST` to drop the half-formed connection — saving a round-trip and (historically) leaving no completed-connection log entry. Raw packet crafting is privileged → needs `NET_RAW`/root. Your `cr-attacker` has `NET_RAW` (we added it in the compose), which is why `-sS` works there.

**`-sT` (connect):**
nmap calls the OS `connect()` syscall. The *kernel* runs the full handshake (`SYN`/`SYN,ACK`/`ACK`), the connection truly establishes, and nmap then closes it. No raw sockets → no privilege needed — but the connection reached the application, so app-level logs (e.g. an Apache access attempt, a failed auth) can record it.

**`-sU` (UDP):**
There's no handshake to abuse. nmap sends an empty (or protocol-specific) UDP datagram and waits:
- reply data → **open**
- ICMP type 3 code 3 (*port unreachable*) → **closed**
- nothing → **open|filtered** (can't tell: the service may have ignored it, or a firewall ate it)
Because "nothing" is ambiguous and ICMP errors are **rate-limited** by the target OS, nmap retransmits and waits — hence slow. You still must do it: DNS (53), SNMP (161), DHCP (67/68), NTP (123) are UDP.

## Why "Not shown: 999 closed ports (reset)" is the real lesson
That one line is the target **leaking its own posture**. Every `RST` is the target confirming "I'm alive, that port's just shut." A hardened host would instead **drop** those probes (no RST) → nmap would report them `filtered`, and you'd learn far less (and scan far slower). So the difference between a chatty `closed` and a silent `filtered` is a *defensive design choice*, and reading which one you got tells you how well the target is firewalled — before you've touched a single service.

## The architect angle (your lane)
- **Default-deny vs default-reject.** The closed/filtered distinction is the packet-level face of a firewall policy decision. Dropping (filtered) hides surface and slows attackers; rejecting (RST) is friendlier to your own diagnostics. You'll design this on real management planes — expose the control plane to its jump host only, filtered to everything else.
- **Detection is behavioural, not per-packet.** No single SYN is malicious; the *pattern* (fan-out of SYNs, one source, mostly RST, short window) is. This is the same shift you'll meet in Level 3 detection engineering — you alert on the shape of traffic, not one packet.
- **AI/ML angle:** port-scan detection is a classic **anomaly-detection** problem on flow data (NetFlow/Zeek conn logs) — exactly the kind of feature (connections-per-source-per-minute, unique-dports) a model on NetMind's telemetry would learn. When you organise your captures (`loot/*.gnmap`, pcaps) now, you're also collecting the labelled "this is a scan" data such a model would train on.

## Go further (optional)
- Read one SYN packet in Wireshark/tshark with `-V` (verbose) and find the SYN flag bit set in the TCP header — see the mechanism as bytes.
- Compare `-sS` vs `-sA` (ACK scan): the ACK scan can't tell open from closed, but it *can* map whether a firewall is stateful — a different question entirely. [nmap scan-type reference](https://nmap.org/book/man-port-scanning-techniques.html).
