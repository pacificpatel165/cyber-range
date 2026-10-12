# Session 2 · Toolbelt check — Brief

_5-minute read. Then go to `02-run.md`._

## The idea in one line
Confirm every tool you'll reach for in the next ten phases is installed and launches — so a missing package never interrupts a real session later.

## Why do this now
You already run Kali-style tooling for cyber-forge, so this is a *skill-check*, not a tutorial. The point is a single pass that proves the offensive toolbelt works and fixes any gaps while nothing's on the line. Each tool below earns its place in a specific phase; knowing what each is for means you reach for the right one without thinking.

## Networking analogy
Same reason you run a `tcpdump` sanity check before trusting a capture setup: verify the instruments before the experiment, not during it.

## The toolbelt (what each is for)
| Tool | Full name / purpose | First used in |
| --- | --- | --- |
| `nmap` | Network Mapper — host/port/service discovery | Phase 1 |
| `ffuf` / `gobuster` | Fuzz Faster U Fool / directory brute-forcer — content discovery | Phase 1 |
| `nikto` | Web server scanner | Phase 4 |
| `nuclei` | Template-based vulnerability scanner | Phase 4 |
| `burpsuite` | Intercepting web proxy (PortSwigger) | Phase 3 |
| `sqlmap` | Automated SQL Injection tool | Phase 5 |
| `hydra` | Online login brute-forcer | Phases 5–7 |
| `john` / `hashcat` | Password crackers (offline) | Phase 7 |
| `wireshark` / `tshark` | Packet analyser | Phases 1, 6 |
| `metasploit` (`msfconsole`) | Exploitation framework | Phase 6 |
| `exiftool` | Metadata extractor | Phase 2 |

## What you'll do this session
Run one check script, read what's missing, install the gaps, re-run until clean. End with a committed record of your toolbelt versions.

## Scope guard
No targets. You're only inspecting and installing on your own machine.
