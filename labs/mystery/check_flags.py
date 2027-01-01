#!/usr/bin/env python3
"""Check the flags you found. It stores only hashes, so reading it spoils nothing.

  python3 labs/mystery/check_flags.py 'CR{first}' 'CR{second}'
Keep the single quotes, or the shell may change the braces.
"""
import hashlib
import sys

KNOWN = {
    "1caa7076497a6ffadef467c816d727227e9128d48b5c913f5762026687aca0c8": 1,
    "5317ca84d6325c37e18f8daac72f9818eb0eb662b6012cde1382a178199b2a1e": 2,
    "dce434cfe756685832a7e36acf4a1195c9fddd3354fccb0dc95eac215ba33454": 3,
    "14f5bdef66ddd0daee0e3842a2c8cba7bf8f865a10e572e56b3350aff488bc7d": 4,
    "e623d71d5253a91bf7513b53e08f47864dd51a331f5278f4fc9114fe305accf6": 5,
}


def score(flags):
    return {KNOWN[h] for f in flags if (h := hashlib.sha256(f.strip().encode()).hexdigest()) in KNOWN}


if __name__ == "__main__":
    flags = sys.argv[1:]
    if not flags:
        sys.exit(__doc__)
    found = score(flags)
    for f in flags:
        print(("  yes  " if score([f]) else "  no   ") + f)
    print(f"{len(found)} of {len(KNOWN)} flags" + (". All found. Phase 1 exam passed!" if len(found) == len(KNOWN) else ""))
