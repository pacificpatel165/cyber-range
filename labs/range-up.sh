#!/usr/bin/env bash
# Start the reusable web targets and print where to reach them.
# Use: bash range-up.sh   (not ./range-up.sh — the Windows-synced tree strips the exec bit)
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
docker compose -f "$DIR/docker-compose.range.yml" up -d
echo
echo "Targets up:"
echo "  DVWA        http://127.0.0.1:8080   (login admin/password, then Create/Reset Database)"
echo "  Juice Shop  http://127.0.0.1:3000"
echo
echo "Verify + prove isolation:  bash $DIR/range-check.sh"
