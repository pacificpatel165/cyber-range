#!/usr/bin/env bash
# Prove the two things that actually keep this lab safe:
#   (1) the targets are reachable from YOUR host,
#   (2) they are bound to loopback (127.0.0.1) only — NOT exposed to your LAN.
set -uo pipefail

JUICE_PORT=$(docker port cr-juice 3000/tcp 2>/dev/null | head -1 | sed 's/.*://')
JUICE_PORT=${JUICE_PORT:-3000}

echo "== (1) Reachable from host =="
for url in "http://127.0.0.1:8080/" "http://127.0.0.1:$JUICE_PORT/"; do
  code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 5 "$url" || true)
  printf "  %-30s HTTP %s\n" "$url" "${code:-000}"
done

echo
echo "== (2) Bound to loopback only (private to this machine, not your LAN) =="
fail=0
for c in cr-dvwa cr-juice; do
  if ! docker ps --format '{{.Names}}' | grep -qx "$c"; then
    printf "  %-10s not running — start it with range-up.sh\n" "$c"; continue
  fi
  # docker port prints the host binding, e.g. '80/tcp -> 127.0.0.1:8080'
  binding=$(docker port "$c" 2>/dev/null | awk '{print $3}' | paste -sd' ' -)
  if echo "$binding" | grep -q '0.0.0.0\|\[::\]'; then
    printf "  %-10s WARNING: bound to %s — reachable from your LAN! fix the ports: line.\n" "$c" "$binding"
    fail=1
  else
    printf "  %-10s OK: bound to %s — loopback only.\n" "$c" "$binding"
  fi
done

echo
echo "== Host listeners (confirm 127.0.0.1, not 0.0.0.0) =="
ss -tlnp 2>/dev/null | grep -E ":8080|:$JUICE_PORT" || echo "  (ss not available — check 'docker port' output above)"

echo
if [ "$fail" -eq 0 ]; then
  echo "Result: targets are private to this machine. Safe to attack."
else
  echo "Result: a target is exposed beyond loopback — DO NOT attack until fixed."
fi
