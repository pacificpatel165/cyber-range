#!/usr/bin/env python3
"""CVSS 3.1 base score, with a plain line for each letter. For learning. Use FIRST's calculator for real reports.

    python3 reporting-kit/cvss.py AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
"""
import math
import sys

# metric: (name, {letter: (word, weight)})
METRICS = {
    "AV": ("From where", {"N": ("the network", .85), "A": ("a nearby network", .62), "L": ("the machine itself", .55), "P": ("by touching it", .2)}),
    "AC": ("Difficulty", {"L": ("low", .77), "H": ("high", .44)}),
    "PR": ("Rights needed", {"N": ("none", .85), "L": ("a normal user", .62), "H": ("an administrator", .27)}),
    "UI": ("A person must help", {"N": ("no", .85), "R": ("yes", .62)}),
    "S": ("Reaches beyond the weak part", {"U": ("no", 0), "C": ("yes", 0)}),
    "C": ("Harm to secrecy", {"H": ("high", .56), "L": ("low", .22), "N": ("none", 0)}),
    "I": ("Harm to correctness", {"H": ("high", .56), "L": ("low", .22), "N": ("none", 0)}),
    "A": ("Harm to availability", {"H": ("high", .56), "L": ("low", .22), "N": ("none", 0)}),
}


def parse(text):
    """Turn 'AV:N/AC:L/...' into a dict. Every letter must be there exactly once."""
    text = text.strip()
    if text.upper().startswith("CVSS:"):
        version, _, text = text.partition("/")
        if version.upper() != "CVSS:3.1":
            raise ValueError(f"{version} is not supported, only CVSS 3.1")
    found = {}
    for part in text.upper().split("/"):
        key, _, value = part.partition(":")
        if key not in METRICS or value not in METRICS[key][1]:
            raise ValueError(f"I do not know {part!r}")
        if key in found:
            raise ValueError(f"{key} is there twice")
        found[key] = value
    missing = [k for k in METRICS if k not in found]
    if missing:
        raise ValueError(f"missing: {', '.join(missing)}")
    return found


def round_up(x):
    """One decimal, always up. The standard does it with whole numbers to avoid rounding errors."""
    n = round(x * 100000)
    return n / 100000 if n % 10000 == 0 else (math.floor(n / 10000) + 1) / 10


def score(m):
    w = {k: METRICS[k][1][v][1] for k, v in m.items()}
    changed = m["S"] == "C"
    if changed:
        w["PR"] = {"N": .85, "L": .68, "H": .5}[m["PR"]]
    iss = 1 - (1 - w["C"]) * (1 - w["I"]) * (1 - w["A"])
    impact = 7.52 * (iss - .029) - 3.25 * (iss - .02) ** 15 if changed else 6.42 * iss
    if impact <= 0:
        return 0.0
    ease = 8.22 * w["AV"] * w["AC"] * w["PR"] * w["UI"]
    return round_up(min((1.08 if changed else 1) * (impact + ease), 10))


def word(s):
    return "None" if s == 0 else "Low" if s < 4 else "Medium" if s < 7 else "High" if s < 9 else "Critical"


def main(args):
    if len(args) != 1 or args[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    try:
        m = parse(args[0])
    except ValueError as err:
        print(f"Cannot read this: {err}")
        return 2
    s = score(m)
    print(f"{s} {word(s)}\n")
    for key, (name, values) in METRICS.items():
        print(f"  {key + ':' + m[key]:<5} {name:<29} {values[m[key]][0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
