# attacker/ — the Cyber-Range Kali box

A disposable **Kali Linux** container that is your attacker machine for this project. Separate from your Cyber-Forge Kali box (no cross-contamination) and separate from your Ubuntu WSL host (which stays clean — it's just the Docker host).

## What's in it
A **curated** CLI toolbelt baked into the image (see `Dockerfile`): nmap, ffuf, gobuster, whatweb, nikto, nuclei, sqlmap, hydra, john, hashcat, tshark, exiftool, metasploit-framework, seclists, plus shell essentials. No GUI tools — Burp Suite / Wireshark GUI run on the host (see the note in `../phase-0-range-setup/session-02-toolbelt-check/02-run.md`).

## How you use it
```bash
# build + start everything (targets + attacker) on cr_range_net
bash ../labs/range-up.sh          # or: docker compose -f docker-compose.range.yml up -d --build

# drop into the attacker box
bash attack.sh                    # == docker exec -it cr-attacker bash

# from inside, the targets resolve by name:
nmap cr-dvwa
ffuf -u http://cr-dvwa/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt
```

The whole Cyber-Range repo is mounted at `/work` inside the container, so scripts and any loot you save land back in the repo.

## Why a container (not tools on your host)
Disposable (rebuild in minutes), reproducible (the `Dockerfile` is the record), and it keeps attack tooling off your daily-driver Ubuntu. Reset any time: `docker compose ... up -d --build --force-recreate attacker`.
