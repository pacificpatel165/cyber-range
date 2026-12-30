#!/usr/bin/env bash
# Print install status + version for every tool the Cyber-Range plan uses.
# Run this INSIDE the attacker box (bash attack.sh). Read-only: installs nothing.
set -uo pipefail

# tool : how to get its version
tools=(
  "nmap|nmap --version | head -1"
  "ffuf|ffuf -V 2>&1 | head -1"
  "gobuster|gobuster --version 2>&1 | head -1"
  "whatweb|whatweb --version 2>&1 | head -1"
  "nikto|nikto -Version 2>&1 | grep -i '^Nikto' | head -1"
  "nuclei|nuclei -version 2>&1 | head -1"
  "sqlmap|sqlmap --version 2>&1 | head -1"
  "hydra|hydra -h 2>&1 | grep -i '^Hydra v' | head -1"
  "john|john 2>&1 | grep -i 'John the Ripper' | head -1"
  "hashcat|hashcat --version 2>&1 | head -1"
  "tshark|tshark --version 2>&1 | grep -i '^TShark' | head -1"
  "msfconsole|msfconsole --version 2>&1 | head -1"
  "exiftool|exiftool -ver 2>&1 | head -1"
  "curl|curl --version | head -1"
)

printf "%-14s %-8s %s\n" "TOOL" "STATUS" "VERSION"
printf "%-14s %-8s %s\n" "----" "------" "-------"
missing=0
for entry in "${tools[@]}"; do
  name="${entry%%|*}"
  vcmd="${entry#*|}"
  if command -v "$name" >/dev/null 2>&1; then
    ver="$(eval "$vcmd" 2>/dev/null | sed -r 's/\x1b\[[0-9;]*m//g' | tr -d '\r')"
    printf "%-14s %-8s %s\n" "$name" "OK" "${ver:0:60}"
  else
    printf "%-14s %-8s\n" "$name" "MISSING"
    missing=$((missing+1))
  fi
done

# seclists is wordlists, not a command — check the directory instead
if [ -d /usr/share/seclists ] || [ -d /opt/seclists ]; then
  printf "%-14s %-8s %s\n" "seclists" "OK" "wordlists at /opt/seclists"
else
  printf "%-14s %-8s\n" "seclists" "MISSING"
  missing=$((missing+1))
fi

echo
echo "Missing: $missing   (anything missing? add it to labs/attacker/Dockerfile and rebuild — not apt-install here)"
echo "Note: Burp Suite / Wireshark GUI are not in this box by design — they run on the host (see 02-run.md)."
