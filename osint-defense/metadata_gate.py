#!/usr/bin/env python3
"""Look for hidden personal data in files before you publish them.  Needs exiftool (it is in cr-attacker).

  python3 osint-defense/metadata_gate.py photo.jpg report.pdf
  python3 osint-defense/metadata_gate.py folder/
  python3 osint-defense/metadata_gate.py --clean out/ photo.jpg     # cleaned COPY, the original stays

Exit code 1 means "do not publish yet", so a script or a Git hook can stop on it.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ASK = {   # exiftool name: what it gives away
    "GPSPosition": "where it was taken", "GPSLatitude": "where it was taken",
    "SerialNumber": "the exact device", "LensSerialNumber": "the exact device", "OwnerName": "the owner",
    "Artist": "a person", "Author": "a person", "Creator": "a person", "LastModifiedBy": "a person", "By-line": "a person",
    "Company": "an organisation", "Manager": "a person", "Template": "an internal file path",
    "Comment": "a note", "UserComment": "a note", "Description": "a note", "Comments": "a note", "HyperlinkBase": "an internal address",
    "Model": "the device model", "HostComputer": "a computer name",
}
CLEANABLE = {".jpg", ".jpeg", ".png"}
SKIP_CREATORS = ("adobe", "canva", "matplotlib", "libreoffice", "writer", "microsoft")     # a program, not a person


def exif(paths):
    done = subprocess.run(["exiftool", "-j", "-n", "--", *map(str, paths)], capture_output=True, text=True)
    if not done.stdout.strip():
        raise RuntimeError(done.stderr.strip() or "exiftool gave no answer")
    return json.loads(done.stdout)


def worries(tags):
    out = {}
    for name, why in ASK.items():
        value = str(tags.get(name, "")).strip()
        if not value or (name == "Creator" and value.lower().startswith(SKIP_CREATORS)) or (name == "Template" and value.lower() in ("normal.dotm", "normal")):
            continue
        if name == "GPSLatitude" and "GPSPosition" in out:
            continue
        out[name] = (why, value[:70])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Find hidden personal data in files")
    ap.add_argument("paths", nargs="+", type=Path)
    ap.add_argument("--clean", metavar="FOLDER", type=Path, help="write cleaned copies of images here")
    a = ap.parse_args(argv)
    if not shutil.which("exiftool"):
        print("exiftool is missing. Run this inside cr-attacker.")
        return 2
    files = [f for p in a.paths for f in (sorted(x for x in p.rglob("*") if x.is_file()) if p.is_dir() else [p])]
    missing = [f for f in files if not f.is_file()]
    if missing or not files:
        print("Not found:", ", ".join(map(str, missing)) or "no files")
        return 2
    bad = 0
    for tags in exif([f.resolve() for f in files]):
        f = Path(tags["SourceFile"])
        if tags.get("Error"):
            print(f"?      {f.name}: {tags['Error']}. Not checked")
            continue
        found = worries(tags)
        print(f"{'STOP ' if found else 'ok   '}  {f.name}")
        for name, (why, value) in found.items():
            print(f"         {name}: {value}   <- {why}")
        bad += bool(found)
        if found and a.clean:
            bad -= clean(f, a.clean)
    print(f"\n{bad} file(s) still to fix." if bad else "\nNothing found in the fields this tool checks. Look at the content too.")
    return 1 if bad else 0


def clean(f, folder):
    """Write a cleaned copy. Return 1 only if a second look finds nothing."""
    if f.suffix.lower() not in CLEANABLE:
        print("         this type needs its own program: Word or LibreOffice for documents, then export a new PDF")
        return 0
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f.name
    if target.resolve() == f.resolve() or target.exists():
        print(f"         {target} exists already. Nothing written")
        return 0
    done = subprocess.run(["exiftool", "-q", "-all=", "-tagsfromfile", "@", "-Orientation", "-o", str(target), "--", str(f)], capture_output=True, text=True)
    if done.returncode or not target.is_file() or worries(exif([target])[0]):
        print(f"         cleaning failed: {done.stderr.strip() or 'data is still there'}")
        return 0
    print(f"         cleaned copy: {target}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
