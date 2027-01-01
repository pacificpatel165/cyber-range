#!/usr/bin/env bash
# Start the reusable web targets and print where to reach them.
# Use: bash range-up.sh   (not ./range-up.sh — the Windows-synced tree strips the exec bit)
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# The browser port of Juice Shop. Another lab (NetMind-AI's Grafana) may already use 3000.
# Inside the lab nothing changes: the attacker always uses http://cr-juice:3000
if [ -z "${JUICE_PORT:-}" ]; then
  JUICE_PORT=$(docker port cr-juice 3000/tcp 2>/dev/null | head -1 | sed 's/.*://' || true)   # already running: keep it
  if [ -z "$JUICE_PORT" ]; then
    JUICE_PORT=3000
    if (exec 3<>/dev/tcp/127.0.0.1/3000) 2>/dev/null; then
      JUICE_PORT=3300
      echo "Port 3000 is in use by something else, so Juice Shop gets 3300 in your browser."
    fi
  fi
fi
export JUICE_PORT
# --build so the Kali attacker image is built on first run (and rebuilt if its
# Dockerfile changed). First build pulls Kali + tools — give it a few minutes.
docker compose -f "$DIR/docker-compose.range.yml" up -d --build
echo
echo "Range up:"
echo "  DVWA        http://127.0.0.1:8080   (login admin/password, then Create/Reset Database)"
echo "  Juice Shop  http://127.0.0.1:$JUICE_PORT"
echo "  Attacker    bash $DIR/attack.sh     (Kali box; targets resolve by name, e.g. nmap cr-dvwa)"
echo
echo "Verify (reachable + loopback-only):  bash $DIR/range-check.sh"
