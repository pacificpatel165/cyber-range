#!/usr/bin/env python3
"""What do your own Git repos tell strangers?  Reads the whole history. Changes nothing, sends nothing.

  python3 osint-defense/repo_leaks.py .                      # this repo
  python3 osint-defense/repo_leaks.py ~/repo-a ~/repo-b

Values are masked on screen, so you can share the output. Use it on repos you own.
"""
import re
import subprocess
import sys
from collections import Counter

PRIVATE_KEY = "-----BEGIN " + r"(?:[A-Z]+ )?PRIVATE KEY-----"
SECRETS = {
    "private key": re.compile(PRIVATE_KEY),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36}\b|\bgithub_pat_\w{60,}"),
    "AWS access key": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "Google API key": re.compile(r"\bAIza[\w-]{35}"),
    "Groq API key": re.compile(r"\bgsk_[A-Za-z0-9]{40,}"),
}
# name:password@server inside a link, for example a database address. ${VARIABLES} and <placeholders> are fine.
LOGIN = re.compile(r"\b[a-z][a-z0-9+.-]*://[^\s:/@'\"<>]+:([^\s@/'\"<>${}]{3,}@[\w.-]+)", re.I)
EMAIL = re.compile(r"(?<![\w.+-])\w[\w.+-]*@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\w.])\+91[ -]?[6-9]\d{4}[ -]?\d{5}(?!\d)")
HARMLESS = re.compile(r"(^git@[\w.-]+|@pytest\.[\w.]+|@(?:openssh\.com|libssh\.org)|(?:^|\+)(?:no-?reply)@(?:github|anthropic)\.com|@[\w.-]+\.(?:png|jpe?g|gif|svg|webp)|@users\.noreply\.github\.com|[@.]example(\.(com|org|net))?|\.(test|invalid|local))$", re.I)


def mask(text):
    if "@" in text:
        name, domain = text.split("@", 1)
        return f"{name[:2]}***@{domain}"
    return text[:4] + "***"


def git(repo, *args):
    done = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, errors="replace")
    if done.returncode:
        raise RuntimeError(done.stderr.strip().splitlines()[0] if done.stderr.strip() else "git failed")
    return done.stdout


def personal(email):
    return "@" in email and not HARMLESS.search(email)


def look(author_lines, patch):
    """Return commit emails, and what was ever added to a file."""
    people = Counter(e for line in author_lines.splitlines() for e in set(line.split()) if personal(e))
    found, path = {}, "?"
    for line in patch.splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else "?"
            continue
        if not line.startswith("+"):
            continue
        hits = [(kind, m[0]) for kind, rx in SECRETS.items() for m in rx.finditer(line)]
        hits += [("login in link", m[1]) for m in LOGIN.finditer(line)]
        line = LOGIN.sub(" ", line)                # or the password would look like an email address
        hits += [("email", m[0]) for m in EMAIL.finditer(line) if personal(m[0])]
        hits += [("phone", m[0]) for m in PHONE.finditer(line)]
        for kind, value in hits:
            found.setdefault((kind, value), path)
    return people, found


def main(repos):
    if not repos:
        print(__doc__)
        return 2
    worst = 0
    for repo in repos:
        print(f"\n{repo}")
        try:
            people, found = look(git(repo, "log", "--all", "--format=%ae %ce"),
                                 git(repo, "log", "--all", "-p", "-U0", "--no-color", "--no-ext-diff"))
            env = [f for f in git(repo, "log", "--all", "--diff-filter=A", "--name-only", "--format=").splitlines()
                   if re.search(r"(^|/)\.env$", f)]
        except (RuntimeError, FileNotFoundError) as err:
            print(f"  could not read: {err}")
            worst = max(worst, 2)
            continue
        for email, count in people.most_common():
            print(f"  commit email   {mask(email):<28} on {count} commits")
        for (kind, value), path in sorted(found.items()):
            print(f"  {kind:<14} {mask(value):<28} first seen in {path}")
        for f in sorted(set(env)):
            print(f"  .env file      {f} was committed once. Check what was in it")
        if any(kind == "login in link" for kind, _ in found):
            print("  -> Open those lines. An invented example is fine. A real password must be changed now.")
        secret = bool(env) or any(kind in SECRETS for kind, _ in found)
        if secret:
            print("  -> Change these secrets now. Deleting the file is not enough: history keeps it.")
            worst = max(worst, 1)
        elif not (people or found):
            print("  nothing found. The patterns are simple, so this is not proof.")
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
