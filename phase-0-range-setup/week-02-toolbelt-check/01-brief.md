# Week 2 · Build your attacker box — Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why a container, not your host](#why-a-container-not-your-host)
- [The toolbelt (baked into the image)](#the-toolbelt-baked-into-the-image)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
Your attacker is a **disposable Kali container** (`cr-attacker`), not your Ubuntu host — build it once, confirm the toolbelt lives inside it, and learn to work *from* it.

![Windows, Ubuntu, Docker and the Kali box inside](img/attacker-box.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why a container, not your host
Your WSL Ubuntu is your daily driver and the Docker host — keep it clean. The attacker box should be:
- **disposable** — `docker rm` and rebuild in minutes; a polluted host can't be reset;
- **reproducible** — the `Dockerfile` *is* the record of what's installed, baked in up front (not apt-installed mid-lab);
- **isolated** — separate from your Cyber-Forge Kali box, so neither project disturbs the other.

The container joins the same network as the targets, so from inside it the targets resolve **by name** — `nmap cr-dvwa`, not `nmap 172.x.x.x`. That's closer to a real engagement than hitting `127.0.0.1`.

## The toolbelt (baked into the image)
| Tool | Full name / purpose | First used in |
| --- | --- | --- |
| `nmap` | Network Mapper — host/port/service discovery | Phase 1 |
| `ffuf` / `gobuster` | Fuzz Faster U Fool / directory brute-forcer — content discovery | Phase 1 |
| `whatweb` | Web tech fingerprinter | Phase 1 |
| `nikto` | Web server scanner | Phase 4 |
| `nuclei` | Template-based vulnerability scanner | Phase 4 |
| `sqlmap` | Automated SQL Injection tool | Phase 5 |
| `hydra` | Online login brute-forcer | Phases 5–7 |
| `john` / `hashcat` | Password crackers (offline) | Phase 7 |
| `tshark` | Packet analyser (CLI) | Phases 1, 6 |
| `exiftool` | Metadata extractor | Phase 2 |
| `metasploit` (`msfconsole`) | Exploitation framework | Phase 6 |
| `seclists` | Wordlists (at `/opt/seclists`) | Phases 1, 4, 5, 7 |

**GUI tools are not in the box.** Burp Suite and the Wireshark GUI run on the host — see the "GUI tools, later" note in `02-run.md`.

## What you'll do this week
Build the attacker image, start it, drop into it, and run one script to confirm every tool is present — then save a versioned baseline.

## Scope guard
No targets attacked. You're only building and inspecting your own attacker container.
