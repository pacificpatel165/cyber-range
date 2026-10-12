#!/usr/bin/env bash
# Start the reusable web targets and print where to reach them.
# Use: bash range-up.sh   (not ./range-up.sh — the Windows-synced tree strips the exec bit)
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# --build so the Kali attacker image is built on first run (and rebuilt if its
# Dockerfile changed). First build pulls Kali + tools — give it a few minutes.
docker compose -f "$DIR/docker-compose.range.yml" up -d --build
echo
echo "Range up:"
echo "  DVWA        http://127.0.0.1:8080   (login admin/password, then Create/Reset Database)"
echo "  Juice Shop  http://127.0.0.1:3000"
echo "  Attacker    bash $DIR/attack.sh     (Kali box; targets resolve by name, e.g. nmap cr-dvwa)"
echo
echo "Verify (reachable + loopback-only):  bash $DIR/range-check.sh"
