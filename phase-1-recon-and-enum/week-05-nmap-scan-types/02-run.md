# Week 5 · Nmap scan types & timing — Run (the mission)

> **Scope:** your own `cr-dvwa` / `cr-juice`, from inside `cr-attacker`. Start the range + enter the box first:
> ```bash
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-up.sh
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/attack.sh      # now you're root@attacker
> ```
> Every step runs **inside the attacker box**, where targets resolve by name.

> **🔄 Start clean (only if the lab behaves oddly).** In the **Ubuntu** window, in the repo folder:
> ```bash
> bash labs/lab-reset.sh          # shows what it would remove
> bash labs/lab-reset.sh --yes    # removes it
> bash labs/range-up.sh
> ```
> Then open DVWA in your browser and choose **Create / Reset Database**. Your files and saved scans stay.

---

## Contents

- [Part A — the quick win: the basic scan, re-read properly (~10 min)](#part-a--the-quick-win-the-basic-scan-re-read-properly-10-min)
  - [A1. Default scan + version (recap, but look harder) (~5 min)](#a1-default-scan--version-recap-but-look-harder-5-min)
  - [A2. Why did it say "reset"? (~5 min)](#a2-why-did-it-say-reset-5-min)
- [Part B — see it on the wire, then compare scan types (~20 min)](#part-b--see-it-on-the-wire-then-compare-scan-types-20-min)
  - [B1. SYN scan — watch open *and* closed on the wire (~8 min)](#b1-syn-scan--watch-open-and-closed-on-the-wire-8-min)
  - [B2. Connect scan — same two ports, spot the difference (~6 min)](#b2-connect-scan--same-two-ports-spot-the-difference-6-min)
  - [B3. UDP — why it's slow and ambiguous (~6 min)](#b3-udp--why-its-slow-and-ambiguous-6-min)
  - [B4. Verify the one-to-one mapping (attacker view ↔ wire view) (~2 min)](#b4-verify-the-one-to-one-mapping-attacker-view--wire-view-2-min)
- [Part C — timing, output, and the defender's view (~15 min)](#part-c--timing-output-and-the-defenders-view-15-min)
  - [C1. What `-T` actually changes (~5 min)](#c1-what--t-actually-changes-5-min)
  - [C2. Machine-readable output (you'll automate this in W10) (~5 min)](#c2-machine-readable-output-youll-automate-this-in-w10-5-min)
  - [C3. The defender's view — how a scan looks from the target (~5 min)](#c3-the-defenders-view--how-a-scan-looks-from-the-target-5-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 25 seconds), then type it yourself**

![Terminal replay. Week 5: SYN scan, seen on the wire](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A — the quick win: the basic scan, re-read properly (~10 min)

### A1. Default scan + version (recap, but look harder) (~5 min)
```bash
nmap cr-dvwa
nmap -sV cr-dvwa
```
> ✅ **You should see:** `80/tcp open http` (and `Apache httpd 2.4.25` with `-sV`), plus a line like **`Not shown: 999 closed tcp ports (reset)`**. Stop on that line — it's the lesson: nmap sent probes to 1000 common ports, and **999 replied with RST** (closed), so only `80` is open. The target *told* nmap which ports are shut, by refusing them.

### A2. Why did it say "reset"? (~5 min)
That `(reset)` is the TCP `RST` flag — the kernel's "nothing's listening here, go away." Prove the open vs closed difference with one port each:
```bash
nmap -p 80,81 cr-dvwa
```
> ✅ **You should see:** `80/tcp open` and `81/tcp closed`. Port 80 → a service answered `SYN/ACK`; port 81 → the kernel answered `RST`. Same probe, different reply, different verdict. **That is port scanning in one command.**

---

## Part B — see it on the wire, then compare scan types (~20 min)

This is the heart of the week: don't just run the scan — **watch the packets** so the scan types stop being flags and become mechanisms.

### B1. SYN scan — watch open *and* closed on the wire (~8 min)
Open **two shells into the attacker box** (`bash attack.sh` in a second terminal): shell 1 captures, shell 2 scans. Scan **two ports on purpose** — `80` (open) and `81` (closed) — so you see both outcomes, and widen the capture filter (`portrange 80-81`) so port 81's packets aren't filtered out.

Shell 1 (capture — `portrange 80-81`, not just port 80):
```bash
tshark -i eth0 -f "host cr-dvwa and tcp portrange 80-81" -c 20 2>/dev/null
```
Shell 2 (the SYN / half-open scan):
```bash
nmap -sS -p 80,81 cr-dvwa
```
> ✅ **You should see** two different packet patterns — and the tell is **who sends the RST**:

| Port | nmap verdict | On the wire (shell 1) | Who sends the RST |
| --- | --- | --- | --- |
| `80` | `open` | `… → 80 [SYN]` · `80 → … [SYN, ACK]` · `… → 80 [RST]` | **you** — half-open teardown |
| `81` | `closed` | `… → 81 [SYN]` · `81 → … [RST, ACK]` | **the target** — nothing listening |

Both show a RST, but the sender is the whole story: on the **open** port *you* send a bare `RST` to tear down the half-open connection (you never sent the final `ACK`); on the **closed** port the *target* answers your `SYN` with `RST, ACK` to refuse it. That's `-sS` doing exactly what the brief described.

### B2. Connect scan — same two ports, spot the difference (~6 min)
Same capture; only the scan type changes.

Shell 1 (capture):
```bash
tshark -i eth0 -f "host cr-dvwa and tcp portrange 80-81" -c 20 2>/dev/null
```
Shell 2 (full `connect()` scan):
```bash
nmap -sT -p 80,81 cr-dvwa
```
> ✅ **You should see** the *open* port behave differently from B1, while the *closed* port looks identical:

| Port | nmap verdict | On the wire (shell 1) | vs. `-sS` (B1) |
| --- | --- | --- | --- |
| `80` | `open` | `SYN` · `SYN, ACK` · **`ACK`** · then teardown (`FIN`/`RST`) | handshake **completes** (not half-open) |
| `81` | `closed` | `SYN` · `RST, ACK` from target | **identical** to `-sS` |

The insight: a **closed** port looks the same under `-sS` and `-sT` — only the **open** port differs. `-sT` asks the OS to fully `connect()`, so the handshake completes and the app is more likely to **log** it; `-sS` never finishes, so older logging often missed it. (As root, nmap defaults to `-sS`; `-sT` is the fallback when you lack raw-socket privilege.)

### B3. UDP — why it's slow and ambiguous (~6 min)
Same two-shell setup as B1/B2 — **but the capture filter changes, and that change *is* the lesson.** A UDP port's "closed" answer doesn't come back as UDP; it comes back as an **ICMP** *port-unreachable*. So you capture `udp or icmp` — filter on `udp` alone (or reuse B1's `tcp` filter) and you'd see your probes leave but miss every reply that explains the result.

Shell 1 (capture — note `udp or icmp`, and a time limit instead of `-c`, since UDP is slow and bursty):
```bash
tshark -i eth0 -f "host cr-juice and (udp or icmp)" -a duration:20 2>/dev/null
```
Shell 2 (the UDP scan):
```bash
nmap -sU --top-ports 10 cr-juice
```
> ✅ **You should see** your probes leave, and only a rate-limited trickle come back:

| What | On the wire (shell 1) | nmap verdict |
| --- | --- | --- |
| probes out | `… → 53 Len=…`, `… → 123 …`, `… → 161 …` (the top-10 UDP ports) | — |
| closed-port reply | `ICMP … Destination unreachable (Port unreachable)` — **far fewer than you sent** (kernel rate-limits ICMP) | `closed` *only if* the ICMP arrives |
| no reply | silence | `open\|filtered` — can't tell |

**Read the asymmetry against B1/B2:** TCP told you "closed" instantly, with a `RST` on the very same connection; UDP makes you *infer* "closed" from a **separate, rate-limited ICMP packet** — and when that ICMP is dropped, delayed, or never sent (a firewall ate it), nmap genuinely can't tell "closed" from "filtered," so it retransmits and waits. That waiting is the **slowness**; the missing/ambiguous ICMP is why ports read `open|filtered`. That's also why the filter needed `icmp`: the decisive packet isn't UDP at all. UDP scanning is painful but unavoidable — DNS, SNMP, DHCP all live here.

### B4. Verify the one-to-one mapping (attacker view ↔ wire view) (~2 min)
Put the scanner's conclusion next to the packets you captured. Every nmap verdict is just its reading of **one** packet exchange:

| nmap says (attacker / scanner view) | …because on the wire (capture view) |
| --- | --- |
| `open` (TCP) | target replied `SYN, ACK` |
| `closed` (TCP) | target replied `RST, ACK` |
| `open\|filtered` (UDP) | no reply, or only rate-limited ICMP — not enough to decide |

That 1:1 correspondence is the point of Part B: a port "state" isn't magic — it's nmap labelling a reply. If the table and your capture ever disagree, trust the **capture**: it's ground truth, and nmap's verdict is an interpretation layered on top of it.

---

## Part C — timing, output, and the defender's view (~15 min)

### C1. What `-T` actually changes (~5 min)
```bash
nmap -sS -p 1-1000 -T4 cr-dvwa      # faster
time nmap -sS -p 1-1000 -T2 cr-dvwa # politer/slower — time it
```
> ✅ **You should see:** `-T2` is clearly slower. **Why it matters:** `-T0`–`-T5` tune *delays between probes* and *parallelism*, not magic. Fast (`-T4/5`) finishes sooner but sends a burst that's trivially obvious in logs / easy to rate-limit; slow (`-T0/1`) spreads probes out to slip under rate-based detection at the cost of time. On your own lab, `-T4` is fine; against something fragile, slower is safer.

### C2. Machine-readable output (you'll automate this in W10) (~5 min)
```bash
mkdir -p /work/loot                            # nmap won't create it for you
nmap -sV -oA /work/loot/cr-dvwa-s5 cr-dvwa     # writes .nmap, .gnmap, .xml
ls -la /work/loot/
```
> ✅ **You should see:** three files. `.nmap` (human), `.gnmap` (greppable — one line per host), `.xml` (for tools/parsers). **Why three:** scanning is step one of a pipeline; later weeks will `grep` the `.gnmap` or parse the `.xml` instead of re-scanning. (The `loot/` folder is git-ignored — results stay local.)

### C3. The defender's view — how a scan looks from the target (~5 min)
You attacked; now flip perspective. A scan is a **burst of SYNs to many ports from one source, most answered with RST**. That pattern (many ports, one source, short time) is exactly what an Intrusion Detection System flags as a port scan. The fix a defender applies: rate-limit new connections, drop to `filtered` (silent) instead of `closed` (RST) so the scanner learns less, and log the source.
> ✅ **You should see / note:** write one line in `notes.md` — "a scan = many SYNs, one source, mostly RST replies; defender hides by dropping silently (filtered) + rate-limiting." That's the detect-and-fix half.

---

## What "done" looks like
You can explain, at the packet level, the difference between `-sS`, `-sT`, and `-sU`; you've *watched* the half-open RST on the wire; you know what `-T` and `-oA` are for; and you can describe how the same scan looks to a defender. That's the foundation every later recon week builds on.
