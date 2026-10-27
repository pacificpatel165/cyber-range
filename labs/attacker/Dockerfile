# Cyber-Range attacker box — a disposable Kali container with a CURATED toolbelt.
# Everything is baked in here (not apt-installed mid-lab), so the image is
# reproducible and your Ubuntu WSL host stays clean.
#
# Build happens via the compose 'attacker' service (needs internet, which the
# host has). At runtime the container joins cr_range_net and reaches the targets
# by name: `nmap cr-dvwa`, `ffuf -u http://cr-dvwa/FUZZ`, etc.
#
# GUI tools (Burp Suite, Wireshark GUI) are deliberately NOT here — see the
# "GUI tools, later" note in session-02/02-run.md. This box is the CLI toolbelt.

FROM kalilinux/kali-rolling

ENV DEBIAN_FRONTEND=noninteractive

# tshark asks (interactively) whether non-root users may capture — preseed 'no'
# so the build never blocks.
RUN echo "wireshark-common wireshark-common/install-setuid boolean false" | debconf-set-selections

RUN apt-get update && apt-get install -y --no-install-recommends \
      # --- recon / enumeration ---
      nmap ffuf gobuster whatweb dnsutils whois theharvester \
      # --- web / scanning ---
      nikto nuclei sqlmap \
      # --- auth / passwords ---
      hydra john hashcat \
      # --- traffic / forensics (CLI only) ---
      tshark exiftool \
      # --- exploitation ---
      metasploit-framework \
      # --- wordlists ---
      seclists \
      # --- shell essentials ---
      curl wget git jq ca-certificates python3 python3-pip \
      iproute2 iputils-ping netcat-traditional vim less \
  && rm -rf /var/lib/apt/lists/*

# SecLists installs under /usr/share/seclists — expose a short, memorable path.
RUN ln -s /usr/share/seclists /opt/seclists 2>/dev/null || true

WORKDIR /work

# Keep the container alive so you can `docker exec -it cr-attacker bash` into it.
CMD ["sleep", "infinity"]
