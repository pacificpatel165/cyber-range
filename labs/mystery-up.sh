#!/usr/bin/env bash
# Start the Week 11 mystery target.   bash labs/mystery-up.sh          the original
#                                     bash labs/mystery-up.sh fixed    after the owner's "fixes"
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
case "${1:-}" in
  "")    export MYSTERY_FIXED=0 ;;
  fixed) export MYSTERY_FIXED=1 ;;
  *)     echo "Use: bash mystery-up.sh [fixed]"; exit 1 ;;
esac
if ! docker ps --format '{{.Names}}' | grep -qx cr-attacker; then
  echo "Start the range first:  bash $DIR/range-up.sh"
  exit 1
fi
docker compose -f "$DIR/mystery/docker-compose.yml" up -d --force-recreate
sleep 2
docker logs cr-mystery 2>&1 | head -3
echo "Target name, from inside cr-attacker: cr-mystery"
