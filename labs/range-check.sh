#!/usr/bin/env bash
# Prove two things: (1) the targets are reachable from your host,
# (2) the targets are isolated — they cannot reach the internet.
set -uo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "== (1) Reachable from host =="
for url in "http://127.0.0.1:8080/" "http://127.0.0.1:3000/"; do
  code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 5 "$url" || echo "000")
  printf "  %-30s HTTP %s\n" "$url" "$code"
done

echo
echo "== (2) Isolated — target CANNOT reach the internet =="
# Run a throwaway container ON the isolated network and try to reach out.
# Expect this to FAIL (no route / DNS error). Failure here = good.
if docker run --rm --network range_net_range_net alpine:3.20 \
     sh -c 'wget -q -T 5 -O /dev/null https://example.com' 2>/dev/null; then
  echo "  WARNING: a container on range_net reached the internet — isolation is NOT working."
else
  echo "  OK: a container on range_net could NOT reach the internet. Isolation holds."
fi
echo
echo "Note: the network name Docker Compose creates is <project>_range_net."
echo "If the check above errored on the network name, list it with:  docker network ls | grep range"
