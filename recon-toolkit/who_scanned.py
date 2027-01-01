#!/usr/bin/env python3
"""The defender's half: find content discovery in an Apache access log.

  docker exec cr-dvwa cat /var/log/apache2/access.log | python3 recon-toolkit/who_scanned.py

It ignores the user agent, because a scanner can send any name it likes.
It counts what a scan cannot hide: many different missing paths, from one address, in one minute.
"""
import re
import sys
from collections import defaultdict

LINE = re.compile(r'^(\S+) \S+ \S+ \[(\d+/\w+/\d+:\d+:\d+):\d+ [^\]]*\] "\S+ (\S+)[^"]*" (\d{3})')
LIMIT = 30      # different missing or forbidden paths per minute. A person clicking makes a few.


def suspects(lines, limit=LIMIT):
    missing = defaultdict(set)
    for line in lines:
        m = LINE.match(line)
        if m and m[4] in ("403", "404"):
            missing[m[1], m[2]].add(m[3])
    return [(ip, minute, len(paths)) for (ip, minute), paths in sorted(missing.items(), key=lambda x: -len(x[1])) if len(paths) > limit]


if __name__ == "__main__":
    found = suspects(sys.stdin)
    for ip, minute, count in found:
        print(f"ALERT  {ip}  {minute}  {count} different missing or forbidden paths in one minute")
    if not found:
        print(f"No address asked for more than {LIMIT} missing paths in one minute.")
