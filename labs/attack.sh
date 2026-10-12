#!/usr/bin/env bash
# Drop into the Cyber-Range Kali attacker box.
# Use: bash attack.sh   (not ./attack.sh — the Windows-synced tree strips the exec bit)
set -euo pipefail
if ! docker ps --format '{{.Names}}' | grep -qx cr-attacker; then
  echo "cr-attacker isn't running. Start the range first:  bash range-up.sh"
  exit 1
fi
exec docker exec -it cr-attacker bash
