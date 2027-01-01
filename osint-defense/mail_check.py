#!/usr/bin/env python3
"""Can a stranger send mail that looks like it comes from this domain?

  python3 osint-defense/mail_check.py example.com              # asks a public DNS resolver. Passive
  python3 osint-defense/mail_check.py northgate.example --zone osint-defense/samples/zone-weak.txt

It reads three public records: MX (who receives), SPF (who may send), DMARC (what to do with fakes).
DKIM cannot be checked from outside without knowing the selector name, so it only reminds you.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

LOOKUPS = re.compile(r"^[+~?-]?(include:|a\b|mx\b|ptr\b|exists:)|^redirect=", re.I)


def join(text):
    """DNS splits long text into quoted parts. Put them together."""
    parts = re.findall(r'"((?:[^"\\]|\\.)*)"', text)
    return "".join(parts) if parts else text.strip()


def parse_dig(text, kind, must_exist=False):
    """Read dig's full answer. "No record" and "the question failed" must never look the same."""
    status = re.search(r"status: (\w+)", text)
    if not status or status[1] not in ("NOERROR", "NXDOMAIN"):
        raise RuntimeError(f"DNS answered {status[1]}" if status else "no answer from the DNS server")
    if must_exist and status[1] == "NXDOMAIN":
        raise RuntimeError("this resolver says the domain does not exist. Check the spelling and your internet access")
    rows = [line.split(None, 4) for line in text.splitlines() if line.strip() and not line.startswith(";")]
    return [join(r[4]) for r in rows if len(r) == 5 and r[3].upper() == kind]


def ask_dns(name, kind):
    done = subprocess.run(["dig", "+noall", "+comments", "+answer", "+time=4", "+tries=2", "-t", kind, "-q", name], capture_output=True, text=True)
    return parse_dig(done.stdout, kind, must_exist=not name.startswith("_"))


def from_zone(path):
    """A small text file:  name TYPE value"""
    rows = [x.split(None, 2) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip() and not x.startswith("#")]
    return lambda name, kind: [join(r[2]) for r in rows if r[0].lower() == name.lower() and r[1].upper() == kind]


def tags(record):
    return {k.strip().lower(): v.strip() for k, _, v in (p.partition("=") for p in record.split(";")) if k.strip()}


def check(domain, ask):
    out = []

    def say(level, text, fix=""):
        out.append((level, text, fix))

    mx = ask(domain, "MX")
    nomail = [m.split()[-1] for m in mx] == ["."]
    say("info", "says it receives no mail (null MX)" if nomail else f"mail goes to: {', '.join(m.split()[-1].rstrip('.') for m in mx) or 'no MX record'}")

    spf = [t for t in ask(domain, "TXT") if t.lower().split(" ")[0] == "v=spf1"]
    if not spf:
        say("bad", "SPF: no record. Nobody knows who may send for this domain", "v=spf1 include:<your mail provider> -all     (or  v=spf1 -all  if you send no mail)")
    elif len(spf) > 1:
        say("bad", "SPF: more than one record, so the check fails for everybody", "Join them into one record")
    else:
        words = spf[0].split()[1:]
        end = next((w.lower() for w in words if w.lower().lstrip("+~?-") == "all"), "")
        if end in ("all", "+all"):
            say("bad", "SPF: ends in +all, so the whole world may send", "End with -all")
        elif end == "?all" or (not end and not any(w.lower().startswith("redirect=") for w in words)):
            say("weak", "SPF: gives no clear answer for unknown senders", "End with -all")
        elif end == "~all":
            say("ok", "SPF: ~all marks unknown senders as suspicious. Fine when DMARC is strict")
        else:
            say("ok", "SPF: only listed senders are allowed")
        n = sum(bool(LOOKUPS.match(w)) for w in words)
        if n > 10:
            say("bad", f"SPF: {n} lookups in this record. The limit is 10, so the check breaks", "Remove senders you no longer use")
        elif n > 7:
            say("weak", f"SPF: {n} lookups here, and included records add more. The limit is 10", "Remove senders you no longer use")

    dmarc = [t for t in ask(f"_dmarc.{domain}", "TXT") if t.lower().replace(" ", "").startswith("v=dmarc1")]
    if len(dmarc) != 1:
        say("bad", "DMARC: no usable record. Receivers get no instruction about fakes" if not dmarc else "DMARC: more than one record, so it is ignored",
            f"_dmarc.{domain}  TXT  v=DMARC1; p=none; rua=mailto:<your reports address>     then move to p=reject")
    else:
        t = tags(dmarc[0])
        p = t.get("p", "").lower()
        if p == "reject":
            say("ok", "DMARC: fakes should be refused (p=reject)")
        elif p == "quarantine":
            say("weak", "DMARC: fakes go to spam (p=quarantine)", "Move to p=reject when your reports look clean")
        else:
            say("bad", "DMARC: p=none only watches. Fakes are still delivered", "Read the reports, then move to p=quarantine and p=reject")
        for tag, who in (("sp", "subdomains"), ("np", "subdomains that do not exist")):
            if t.get(tag, "").lower() == "none" and p != "none":
                say("weak", f"DMARC: {who} are not protected ({tag}=none)", f"{tag}=reject")
        if t.get("t", "").lower() == "y":
            say("weak", "DMARC: test mode is on (t=y)", "Remove it when you are ready")
        if "pct" in t:
            say("info", "DMARC: pct is from the old standard (RFC 7489). RFC 9989 removed it in May 2026")
        if "rua" not in t:
            say("info", "DMARC: no rua address, so the owner gets no reports")
    say("info", "DKIM: not checked. Look at the headers of a real mail from this domain")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check a domain's public mail protection")
    ap.add_argument("domain")
    ap.add_argument("--zone", help="read records from a text file, no network")
    a = ap.parse_args(argv)
    if not re.fullmatch(r"(?!-)[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+", a.domain):
        print("That does not look like a domain name.")
        return 2
    try:
        rows = check(a.domain, from_zone(a.zone) if a.zone else ask_dns)
    except (RuntimeError, OSError) as err:
        print(f"Could not check, so there is no result: {err}")
        return 2
    print(a.domain)
    for level, text, fix in rows:
        print(f"  {level.upper():<5} {text}" + (f"\n        fix: {fix}" if fix else ""))
    bad = any(level == "bad" for level, *_ in rows)
    weak = any(level == "weak" for level, *_ in rows)
    print("Result:", "a fake From address can probably reach people" if bad else "protected, with gaps" if weak else "well protected against a fake From address")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
