#!/usr/bin/env bash
# Stop the reusable web targets.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
docker compose -f "$DIR/docker-compose.range.yml" down
echo "Targets stopped."
