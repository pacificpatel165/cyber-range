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

## Go further — read the half-open on the wire, byte by byte (`-V`)

`tshark -V` prints the **full dissection** of every packet instead of the one-line summary. Run it while you fire a SYN scan and you can watch the half-open happen field by field:
```bash
# shell 1 — verbose dissection, stop after the handshake packets
tshark -V -i eth0 -f "host cr-dvwa and tcp port 80" -c 10 2>/dev/null
# shell 2
nmap -sS -p 80 cr-dvwa
```
You'll get three TCP frames. **Don't read all 300 lines — jump to these fields**, which tell the whole story:

| Frame | Who → who (`Source/Destination Address`) | The flag line to find | Reads as |
| --- | --- | --- | --- |
| **1** | `172.19.0.2` (you) → `172.19.0.3` (dvwa) | `Flags: 0x002 (SYN)` → `.... .... ..1. = Syn: Set`; compact `[TCP Flags: ··········S·]` | "open a connection to port 80" (Expert Info: *Connection establish request (SYN)*) |
| **2** | `172.19.0.3` (dvwa) → `172.19.0.2` (you) | `Flags: 0x012 (SYN, ACK)` → both `Acknowledgment: Set` **and** `Syn: Set` | the target says **OPEN** (Expert Info: *Connection establish acknowledge (SYN+ACK)*) |
| **3** | `172.19.0.2` (**you**) → `172.19.0.3` (dvwa) | `Flags: 0x004 (RST)` → `.... .... .1.. = Reset: Set`; `Window: 0` | **your** half-open abort — you never send the final ACK (Expert Info: *Connection reset (RST)*) |

**What to look for, and why it matters:**
- **The `Flags: 0x0XX` line + its bit breakdown.** This is the mechanism as bytes: `0x002` = SYN only, `0x012` = SYN+ACK, `0x004` = RST. Every scan type is just a choice of which of these you send and which you get back.
- **`Source Address` / `Destination Address` on each frame — read the *direction*.** It proves *who* sends the RST: on an **open** port the RST comes **from you** (frame 3, `.2 → .3`) as the teardown; on a **closed** port the RST would come **from the target** (`.3 → .2`) as a refusal. Same flag, opposite sender — exactly the B1 lesson, now visible in the header.
- **The `[Expert Info ...]` chat lines** — tshark narrates the state machine for you (*SYN* → *SYN+ACK* → *RST*). Handy sanity check that you're reading the right packet.
- **`Window: 0` on the RST** (frame 3): a reset carries no real window because there's no connection to advance — a small tell that this isn't a normal close.
- **Two MAC addresses swap each frame** (`Ethernet II, Src/Dst`): the same direction flip at Layer 2 — useful when you later filter captures by host.

> Tip: `-V` is for reading *one or a few* packets deeply. For many packets, stay on the one-line summary (no `-V`); add `-V` only when you want to prove a single packet's flags to yourself.

## Even further (optional)
- Compare `-sS` vs `-sA` (ACK scan): the ACK scan can't tell open from closed, but it *can* map whether a firewall is **stateful** — a different question entirely. [nmap scan-type reference](https://nmap.org/book/man-port-scanning-techniques.html).
