#!/usr/bin/env bash
# Print install status + version for every tool the Cyber-Range plan uses.
# Read-only: installs nothing. Use: bash check-toolbelt.sh
set -uo pipefail

# tool : how to get its version
tools=(
  "nmap|nmap --version | head -1"
  "ffuf|ffuf -V 2>&1 | head -1"
  "gobuster|gobuster version 2>&1 | head -1"
  "nikto|nikto -Version 2>&1 | grep -i version | head -1"
  "nuclei|nuclei -version 2>&1 | head -1"
  "sqlmap|sqlmap --version 2>&1 | head -1"
  "hydra|hydra -h 2>&1 | head -1"
  "john|john 2>&1 | head -1"
  "hashcat|hashcat --version 2>&1 | head -1"
  "wireshark|wireshark --version 2>&1 | head -1"
  "tshark|tshark --version 2>&1 | head -1"
  "msfconsole|msfconsole --version 2>&1 | head -1"
  "exiftool|exiftool -ver 2>&1 | head -1"
  "curl|curl --version | head -1"
  "docker|docker --version | head -1"
)

printf "%-14s %-8s %s\n" "TOOL" "STATUS" "VERSION"
printf "%-14s %-8s %s\n" "----" "------" "-------"
missing=0
for entry in "${tools[@]}"; do
  name="${entry%%|*}"
  vcmd="${entry#*|}"
  if command -v "$name" >/dev/null 2>&1; then
    ver="$(eval "$vcmd" 2>/dev/null | tr -d '\r')"
    printf "%-14s %-8s %s\n" "$name" "OK" "${ver:0:60}"
  else
    printf "%-14s %-8s\n" "$name" "MISSING"
    missing=$((missing+1))
  fi
done
echo
echo "Missing: $missing   (install the missing ones, then re-run)"
