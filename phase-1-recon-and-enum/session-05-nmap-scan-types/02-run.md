# Session 5 · Nmap scan types & timing — Run (the mission)

> **Scope:** your own `cr-dvwa` / `cr-juice`, from inside `cr-attacker`. Start the range + enter the box first:
> ```bash
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/range-up.sh
> bash ~/MyWorkSpace/AI_Projects/Cyber-Range/labs/attack.sh      # now you're root@attacker
> ```
> Every step runs **inside the attacker box**, where targets resolve by name.

---

## Contents

- [Part A — the quick win: the basic scan, re-read properly (~10 min)](#part-a--the-quick-win-the-basic-scan-re-read-properly-10-min)
  - [A1. Default scan + version (recap, but look harder) (~5 min)](#a1-default-scan--version-recap-but-look-harder-5-min)
  - [A2. Why did it say "reset"? (~5 min)](#a2-why-did-it-say-reset-5-min)
- [Part B — see it on the wire, then compare scan types (~20 min)](#part-b--see-it-on-the-wire-then-compare-scan-types-20-min)
  - [B1. Capture the handshake while you scan (~8 min)](#b1-capture-the-handshake-while-you-scan-8-min)
  - [B2. Now a full connect scan — spot the difference (~6 min)](#b2-now-a-full-connect-scan--spot-the-difference-6-min)
  - [B3. UDP — why it's slow and ambiguous (~6 min)](#b3-udp--why-its-slow-and-ambiguous-6-min)
- [Part C — timing, output, and the defender's view (~15 min)](#part-c--timing-output-and-the-defenders-view-15-min)
  - [C1. What `-T` actually changes (~5 min)](#c1-what--t-actually-changes-5-min)
  - [C2. Machine-readable output (you'll automate this in S10) (~5 min)](#c2-machine-readable-output-youll-automate-this-in-s10-5-min)
  - [C3. The defender's view — how a scan looks from the target (~5 min)](#c3-the-defenders-view--how-a-scan-looks-from-the-target-5-min)
- [What "done" looks like](#what-done-looks-like)

---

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

This is the heart of the session: don't just run the scan — **watch the packets** so the scan types stop being flags and become mechanisms.

### B1. Capture the handshake while you scan (~8 min)
Open **two shells into the attacker box** (`bash attack.sh` in a second terminal). In shell 1, start a capture; in shell 2, scan.

Shell 1 (capture):
```bash
tshark -i eth0 -f "host cr-dvwa and tcp port 80" -c 10 2>/dev/null
```
Shell 2 (the SYN / half-open scan):
```bash
nmap -sS -p 80 cr-dvwa
```
> ✅ **You should see (in shell 1):** three packets for the open port — `… → 80 [SYN]`, `80 → … [SYN, ACK]`, then **`… → 80 [RST]`** sent by *your* box. That RST is the "half-open": nmap got its answer (SYN-ACK = open) and **tore the connection down before completing it** — it never sent the final ACK. You just watched `-sS` do exactly what the brief described.

### B2. Now a full connect scan — spot the difference (~6 min)
Shell 1:
```bash
tshark -i eth0 -f "host cr-dvwa and tcp port 80" -c 10 2>/dev/null
```
Shell 2:
```bash
nmap -sT -p 80 cr-dvwa
```
> ✅ **You should see:** this time the handshake **completes** — `SYN`, `SYN/ACK`, **`ACK`** (not RST) — and then a teardown (`FIN`/`RST`). `-sT` asked the OS to fully `connect()`, so the session was really established. **That's why `-sT` is more likely to be logged by the application** (the connection reached the app), while `-sS` often didn't. (Note: as root, nmap defaults to `-sS`; `-sT` is the fallback when you lack raw-socket privilege.)

### B3. UDP — why it's slow and ambiguous (~6 min)
```bash
nmap -sU --top-ports 10 cr-juice
```
> ✅ **You should see:** it takes noticeably longer, and ports come back `open|filtered` (that bar means "nmap can't tell"). **Why:** UDP has no handshake. Silence could mean "open and didn't reply" *or* "a firewall dropped it" — nmap can't distinguish, so it waits and retransmits, which is slow. Closed UDP ports are only known when the target sends an ICMP *port-unreachable*, and OSes rate-limit those. This is why UDP scanning is painful but unavoidable (DNS/SNMP/DHCP live there).

---

## Part C — timing, output, and the defender's view (~15 min)

### C1. What `-T` actually changes (~5 min)
```bash
nmap -sS -p 1-1000 -T4 cr-dvwa      # faster
time nmap -sS -p 1-1000 -T2 cr-dvwa # politer/slower — time it
```
> ✅ **You should see:** `-T2` is clearly slower. **Why it matters:** `-T0`–`-T5` tune *delays between probes* and *parallelism*, not magic. Fast (`-T4/5`) finishes sooner but sends a burst that's trivially obvious in logs / easy to rate-limit; slow (`-T0/1`) spreads probes out to slip under rate-based detection at the cost of time. On your own lab, `-T4` is fine; against something fragile, slower is safer.

### C2. Machine-readable output (you'll automate this in S10) (~5 min)
```bash
mkdir -p /work/loot                            # nmap won't create it for you
nmap -sV -oA /work/loot/cr-dvwa-s5 cr-dvwa     # writes .nmap, .gnmap, .xml
ls -la /work/loot/
```
> ✅ **You should see:** three files. `.nmap` (human), `.gnmap` (greppable — one line per host), `.xml` (for tools/parsers). **Why three:** scanning is step one of a pipeline; later sessions will `grep` the `.gnmap` or parse the `.xml` instead of re-scanning. (The `loot/` folder is git-ignored — results stay local.)

### C3. The defender's view — how a scan looks from the target (~5 min)
You attacked; now flip perspective. A scan is a **burst of SYNs to many ports from one source, most answered with RST**. That pattern (many ports, one source, short time) is exactly what an Intrusion Detection System flags as a port scan. The fix a defender applies: rate-limit new connections, drop to `filtered` (silent) instead of `closed` (RST) so the scanner learns less, and log the source.
> ✅ **You should see / note:** write one line in `notes.md` — "a scan = many SYNs, one source, mostly RST replies; defender hides by dropping silently (filtered) + rate-limiting." That's the detect-and-fix half.

---

## What "done" looks like
You can explain, at the packet level, the difference between `-sS`, `-sT`, and `-sU`; you've *watched* the half-open RST on the wire; you know what `-T` and `-oA` are for; and you can describe how the same scan looks to a defender. That's the foundation every later recon session builds on.
