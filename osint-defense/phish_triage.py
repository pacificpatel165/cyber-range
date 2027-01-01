#!/usr/bin/env python3
"""Sort a suspicious mail, without opening any link or attachment.

  python3 osint-defense/phish_triage.py osint-defense/samples/mail-1.eml
  python3 osint-defense/phish_triage.py *.eml --trusted northgate.example --my-server mx.northgate.example

It reads a saved .eml file as text. It never contacts the sender, a link or any server.
"No warning sign" does NOT mean safe: a mail from a stolen, real account passes every check here.
"""
import argparse
import re
import sys
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

LURES = {
    "hurry": r"\b(urgent|immediately|within \d+ (hours?|minutes?)|final notice|today only|suspended|expires? today)\b",
    "money or a new account": r"\b(new bank account|changed? (our|the) bank|gift cards?|wire transfer|payment details|UPI)\b",
    "secrecy": r"\b(confidential|do not (tell|call|discuss)|keep this between us|can'?t talk)\b",
    "password or code": r"\b(verify your (account|password)|one[- ]time (code|password)|OTP|confirm your password)\b",
}
RISKY = {".exe", ".js", ".vbs", ".scr", ".bat", ".cmd", ".lnk", ".iso", ".img", ".hta", ".html", ".htm", ".docm", ".xlsm", ".zip", ".rar", ".7z"}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.href, self.words, self.text = [], None, "", ""

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.href, self.words = dict(attrs).get("href") or "", ""

    def handle_data(self, data):
        self.text += data + " "
        if self.href is not None:
            self.words += data

    def handle_endtag(self, tag):
        if tag == "a" and self.href is not None:
            self.links.append((self.words.strip(), self.href))
            self.href = None


def domain(address):
    return parseaddr(str(address or ""))[1].rpartition("@")[2].lower()


def inside(host, trusted):
    return any(host == t or host.endswith("." + t) for t in trusted)


def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[-1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def lookalike(host, trusted):
    """Is this host dressed up as a trusted one?"""
    if not host or inside(host, trusted):
        return None
    plain = host.replace("rn", "m").replace("vv", "w").translate(str.maketrans("0135", "oles"))
    for t in trusted:
        name = t.split(".")[0]
        parts = re.split(r"[.-]", host) + re.split(r"[.-]", plain)
        if name in parts or plain.endswith(t) or any(len(name) > 4 and 0 < distance(p, name) <= 2 for p in parts):
            return t
    return None


def triage(raw, trusted=(), my_server=""):
    mail = BytesParser(policy=policy.default).parsebytes(raw)
    signs = []
    name, sender = parseaddr(str(mail["From"] or ""))
    home = domain(mail["From"])
    for header, label in (("Return-Path", "bounces go to"), ("Reply-To", "your reply goes to")):
        other = domain(mail[header])
        if other and other != home and not inside(other, [home]) and not inside(home, [other]):
            signs.append(f"{label} {other}, but the mail says it is from {home}")
    shown = re.search(r"[\w.+-]+@([\w.-]+)", name)
    if shown and shown[1].lower() != home:
        signs.append(f"the display name shows {shown[1]}, the real address is at {home}")
    if (fake := lookalike(home, trusted)):
        signs.append(f"{home} imitates {fake}")

    # Only the result written by your OWN mail server counts. An attacker can add a false one.
    results = [str(r) for r in mail.get_all("Authentication-Results", []) if not my_server or str(r).split(";")[0].strip().lower() == my_server.lower()]
    if results:
        for check, verdict in re.findall(r"\b(spf|dkim|dmarc)=(\w+)", results[0], re.I):
            if verdict.lower() in ("fail", "softfail", "permerror"):
                signs.append(f"{check.upper()} result is {verdict.lower()}")
    else:
        signs.append("no check result from your own mail server" if my_server else "no SPF, DKIM or DMARC result in the headers")

    page, text, links = Links(), "", []
    for part in mail.walk():
        if part.is_multipart():
            continue
        file = part.get_filename()
        if file:
            if Path(file.lower()).suffix in RISKY:
                signs.append(f"risky attachment type: {file}")
            continue
        if part.get_content_maintype() == "text":
            body = part.get_content()
            if part.get_content_subtype() == "html":
                page.feed(body)
            else:
                text += body
                links += [("", u) for u in re.findall(r"https?://[^\s<>\"]+", body)]
    for words, href in links + page.links:
        host = (urlsplit(href).hostname or "").lower()
        said = re.search(r"(?:https?://)?((?:[\w-]+\.)+[a-z]{2,})", words, re.I)
        if said and host and said[1].lower() != host and not inside(host, [said[1].lower()]):
            signs.append(f"a link shows {said[1]} but opens {host}")
        if re.fullmatch(r"[\d.]+", host) or host.startswith("xn--") or ".xn--" in host:
            signs.append(f"a link hides its real name: {host}")
        if (fake := lookalike(host, trusted)):
            signs.append(f"a link to {host} imitates {fake}")
    for what, rx in LURES.items():
        if re.search(rx, f"{mail['Subject']} {text} {page.text}", re.I):
            signs.append(f"pressure: {what}")
    return sender, str(mail["Subject"] or ""), list(dict.fromkeys(signs))


def verdict(signs):
    hard = [s for s in signs if not s.startswith("pressure")]
    if len(hard) >= 2 or (hard and len(signs) > len(hard)):
        return "LIKELY PHISHING"
    return "CHECK BY ANOTHER CHANNEL" if signs else "no warning sign (not proof that it is safe)"


def clean(text):
    return "".join(c if c.isprintable() else " " for c in text)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sort suspicious mails")
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--trusted", action="append", default=[], help="a domain you really deal with. Repeat for more")
    ap.add_argument("--my-server", default="", help="the name your mail server writes in Authentication-Results")
    a = ap.parse_args(argv)
    for f in a.files:
        sender, subject, signs = triage(f.read_bytes(), [t.lower() for t in a.trusted], a.my_server)
        print(f"\n{clean(f.name)}\n  from     {clean(sender)}\n  subject  {clean(subject)}")
        for s in signs:
            print(clean(f"  - {s}"))
        print(f"  => {verdict(signs)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
