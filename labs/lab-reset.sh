#!/usr/bin/env bash
# Put the lab back to a clean start.
#   bash labs/lab-reset.sh          shows what is there. Changes nothing
#   bash labs/lab-reset.sh --yes    removes it
# Removes only Cyber-Range containers and networks. It keeps your files, scan results (loot/),
# Docker images, and every other project, such as NetMind-AI and cyber-forge.
set -uo pipefail
case "${1:-}" in
  "")    DO=0 ;;
  --yes) DO=1 ;;
  *)     echo "Use: bash labs/lab-reset.sh [--yes]"; exit 2 ;;
esac
if ! docker info >/dev/null 2>&1; then
  echo "Docker does not answer, so nothing was checked. Start Docker Desktop first."
  exit 1
fi
found=0; failed=0
remove() {   # remove <text> <docker command...>
  found=$((found + 1))
  if [ "$DO" = 0 ]; then echo "  - $1"; return; fi
  if "${@:2}" >/dev/null 2>&1; then echo "  removed  $1"; else echo "  FAILED   $1"; failed=$((failed + 1)); fi
}
# Compose writes a project label on everything it makes. That label is the only thing we trust.
for project in cr-mystery cr-phase0-proxy cyber-range; do
  for id in $(docker ps -aq --filter "label=com.docker.compose.project=$project"); do
    remove "container $(docker inspect -f '{{.Name}}' "$id" | tr -d /)" docker rm -f "$id"
  done
  for id in $(docker network ls -q --filter "label=com.docker.compose.project=$project"); do
    remove "network $(docker network inspect -f '{{.Name}}' "$id")" docker network rm "$id"
  done
done
echo
if [ "$found" = 0 ]; then echo "Already clean."
elif [ "$DO" = 0 ]; then echo "$found item(s). Nothing changed. To remove them:  bash labs/lab-reset.sh --yes"; exit 0
elif [ "$failed" -gt 0 ]; then echo "$failed item(s) could not be removed. Close every Kali window and run this again."; exit 1
else echo "Clean."; fi
echo "Start fresh:  bash labs/range-up.sh"
echo "Then open DVWA once and choose Create / Reset Database."
