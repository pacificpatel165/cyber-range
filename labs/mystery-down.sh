#!/usr/bin/env bash
# Stop and remove the Week 11 mystery target. Run this before range-down.sh.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
docker compose -f "$DIR/mystery/docker-compose.yml" down
