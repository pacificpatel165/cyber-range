#!/usr/bin/env bash
# Prove two things: (1) the targets are reachable from your host,
# (2) the ACTUAL targets are isolated — they cannot reach the internet.
set -uo pipefail

echo "== (1) Reachable from host =="
for url in "http://127.0.0.1:8080/" "http://127.0.0.1:3000/"; do
  code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 5 "$url" || echo "000")
  printf "  %-30s HTTP %s\n" "$url" "$code"
done

echo
echo "== (2) Isolated — the targets themselves CANNOT reach the internet =="
# Test the REAL containers (cr-dvwa, cr-juice), not a stand-in. Each tries to
# reach out; on an internal-only network this must FAIL. Failure here = good.
for c in cr-dvwa cr-juice; do
  if ! docker ps --format '{{.Names}}' | grep -qx "$c"; then
    printf "  %-10s not running — start it with range-up.sh\n" "$c"
    continue
  fi
  # try curl, fall back to wget, fall back to a raw /dev/tcp probe — whatever the image has
  if docker exec "$c" sh -c '
        (command -v curl >/dev/null && curl -s -m 5 https://example.com >/dev/null) ||
        (command -v wget >/dev/null && wget -q -T 5 -O /dev/null https://example.com) ||
        (timeout 5 sh -c ": </dev/tcp/example.com/443")
     ' 2>/dev/null; then
    printf "  %-10s WARNING: reached the internet — isolation is NOT working.\n" "$c"
  else
    printf "  %-10s OK: could NOT reach the internet. Caged.\n" "$c"
  fi
done

echo
echo "They should still reach EACH OTHER (same segment):"
if docker exec cr-dvwa sh -c 'timeout 5 sh -c ": </dev/tcp/cr-juice/3000"' 2>/dev/null; then
  echo "  OK: cr-dvwa can reach cr-juice:3000 — intra-range traffic works."
else
  echo "  note: intra-range probe failed (fine if cr-juice is still booting)."
fi
