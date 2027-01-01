#!/usr/bin/env python3
"""SPOILER below the first lines: read the code only after the exam.

  python3 labs/paper-trail/case.py questions
  python3 labs/paper-trail/case.py answer 1 "your answer"
  python3 labs/paper-trail/case.py left my-copy/            # what does this folder still give away?
"""
import hashlib
import re
import sys
import zipfile
from pathlib import Path

QUESTIONS = [
    ('Which VPN product and version does the company use? (product version)',
     "f61a21e210a3a0b00839d477bead57bdb89a890ca8785d7d9140a509650cb7be"),
    ("What do login names look like? Give Asha's.",
     "4063001c637eaccc0f2db0a02651686d159b64bb16383372dbfbca188c4170ae"),
    ('Which old machine name is in the certificate log?',
     "51dbe849ab559a0ba32f4d80f47b345ac85db2ebd2e48c5379865765dc28c575"),
    ('Which DMARC policy is set? (one word)',
     "140bedbf9c3f6d56a9846d2ba7088798683f4da0c248231336e6a05679e4fdfe"),
    ('Who approves supplier payments? (first name)',
     "b22b87fd8ac6c19a6ed4ffd686a6130f5972367a9520a1b8aef33b8b5b5e3340"),
    ('On which date in January does that person leave the office? (number)',
     "4fc82b26aecb47d2868c4efbe3581732a3e7cbcc6c2efb32062c08170a05eeb8"),
    ('What is the name of the internal file server?',
     "c4d4e2da33fbc7951d56c41ffdfaf9d39afce1da8f33cabff3bea7dc8d0b794f"),
    ('Which machine holds the backups? (short name)',
     "7d5bd8a2908f0bde1031693e8b28f996ed97631399c625b894a1c03f8edb5653"),
]


# ------------------------------ spoilers from here ------------------------------
FACTS = [
    ("the remote access product and its version", r"FortressGate[^\n]*\b\d+\.\d+"),
    ("how login names are built", r"\b(asha\.rao|vikram\.shah)\b"),
    ("an old machine name in the certificate log", r"old-vpn\.northgate\.example"),
    ("mail that is easy to fake (DMARC only watches)", r"v=DMARC1;\s*p=none"),
    ("who approves payments", r"approves every supplier payment"),
    ("when that person is away", r"from 11 to 15 January"),
    ("the internal file server", r"FS-DEL-02"),
    ("where the backups are", r"nas-backup"),
]


def normal(text):
    words = re.sub(r"[,\\/]", " ", text.lower()).split()
    return " ".join(w for w in words if w not in ("vpn", "version", "v")).strip(" .")


def right(number, text):
    return hashlib.sha256(normal(text).encode()).hexdigest() == QUESTIONS[number - 1][1]


def read(path):
    data = path.read_bytes()
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            data = b"\n".join(z.read(n) for n in z.namelist() if n.endswith(".xml"))
    return data.decode("utf-8", "replace")


def left(folder):
    texts = {f: read(f) for f in sorted(Path(folder).rglob("*")) if f.is_file()}
    return [(what, [f.name for f, t in texts.items() if re.search(rx, t, re.I)]) for what, rx in FACTS]


def main(args):
    if args[:1] == ["questions"]:
        for i, (q, _) in enumerate(QUESTIONS, 1):
            print(f"{i}. {q}")
    elif args[:1] == ["answer"] and len(args) == 3 and args[1].isdigit() and 1 <= int(args[1]) <= len(QUESTIONS):
        ok = right(int(args[1]), args[2])
        print("Right." if ok else "Not yet. Check the spelling in the source, or look in another file.")
        return 0 if ok else 1
    elif args[:1] == ["left"] and len(args) == 2 and Path(args[1]).is_dir() and any(Path(args[1]).iterdir()):
        rows = left(args[1])
        for what, where in rows:
            print(f"  {'STILL PUBLIC' if where else 'gone        '}  {what}" + (f"   ({', '.join(where)})" if where else ""))
        print(f"{sum(bool(w) for _, w in rows)} of {len(rows)} facts are still public")
    else:
        print(__doc__.replace("SPOILER below the first lines: read the code only after the exam.\n\n", "Use:\n"))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
