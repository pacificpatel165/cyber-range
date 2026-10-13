# Session 5 · Nmap scan types — Notes

> Your space. Claude never touches anything under **My capture**.

## My capture
<!-- Your own notes, pastes, the packet you caught. -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `nmap cr-dvwa` / `-sV` | default top-1000 scan / + version | run from `cr-attacker` (targets resolve by name) |
| `Not shown: 999 closed ports (reset)` | target refused 999 ports with RST | `closed`=RST reply, `filtered`=silence (firewall drop) |
| `-sS` | SYN/half-open scan | needs root/`NET_RAW` (attacker box has it); ends with your RST |
| `-sT` | full connect scan | no privilege needed; completes handshake → app may log it |
| `-sU --top-ports 10` | UDP scan | slow + `open\|filtered` ambiguity (no handshake; ICMP rate-limited) |
| `tshark -i eth0 -f "host cr-dvwa and tcp port 80" -c 10` | watch the handshake | the outbound `RST` after `SYN,ACK` = the half-open abort |
| `-T0..-T5` | timing (probe delay + parallelism) | `-T4` fine on lab; slower = harder to rate-detect |
| `-oA <base>` | write .nmap/.gnmap/.xml | put under `/work/loot/` (git-ignored); parse later, don't re-scan |
| `-p-` | scan all 65535 ports | ~65× slower than default; catches services on odd/high ports |
