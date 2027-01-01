#!/usr/bin/env python3
"""Recon toolkit: ports, services, web profile, content discovery, report, diff.

Run inside cr-attacker:
  python3 recon-toolkit/recon.py check
  python3 recon-toolkit/recon.py scan cr-dvwa cr-juice
  python3 recon-toolkit/recon.py diff cr-dvwa            # last two runs of one target
  python3 recon-toolkit/recon.py report <run.json>       # rebuild the Markdown report

Only names in scope.txt are scanned, and only if they resolve to a private address.
Python standard library, plus nmap and ffuf.
"""
import argparse
import html
import http.client
import ipaddress
import json
import re
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOOT = HERE.parent / "loot" / "recon"            # git-ignored
WORDLIST = Path("/opt/seclists/Discovery/Web-Content/common.txt")
WANTED_HEADERS = ("content-security-policy", "x-frame-options", "x-content-type-options")


class StageError(Exception):
    """A step could not finish. It is recorded in the run, never hidden."""


# ---------- scope guard ----------

def allowed_names(scope_file=HERE / "scope.txt"):
    lines = scope_file.read_text(encoding="utf-8").splitlines()
    return {line.split("#")[0].strip().lower() for line in lines} - {""}


def check_scope(target, names, resolve=socket.gethostbyname):
    """Return the address to scan, or raise PermissionError."""
    if target.lower() not in names:
        raise PermissionError(f"'{target}' is not in scope.txt")
    try:
        ip = resolve(target)
    except OSError as err:
        raise PermissionError(f"'{target}' does not resolve. Is the range up?") from err
    if not ipaddress.ip_address(ip).is_private:
        raise PermissionError(f"'{target}' resolves to {ip}, a public address")
    return ip


# ---------- running tools ----------

def run(cmd, timeout):
    """Run a command as a list (no shell) and return its output."""
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except FileNotFoundError as err:
        raise StageError(f"{cmd[0]} is not installed") from err
    except subprocess.TimeoutExpired as err:
        raise StageError(f"{cmd[0]} did not finish in {timeout} seconds") from err
    if done.returncode:
        why = (done.stderr.strip() or done.stdout.strip() or "no message").splitlines()[-1]
        raise StageError(f"{cmd[0]} failed: {why}")
    return done.stdout


# ---------- stage 1 and 2: ports, then services on the open ones ----------

def parse_nmap(xml_text):
    root = ET.fromstring(xml_text)
    if root.find("host") is None:
        raise StageError("nmap reported no host")
    ports = []
    for p in root.iter("port"):
        if p.find("state").get("state") != "open":
            continue
        s = p.find("service")
        s = {} if s is None else s.attrib
        label = " ".join(x for x in (s.get("product"), s.get("version")) if x)
        sure = s.get("method") == "probed"       # "table" means a guess from the port number
        ports.append({"port": int(p.get("portid")), "service": s.get("name", "unknown"),
                      "version": label, "confirmed": sure and bool(label)})
    return sorted(ports, key=lambda p: p["port"])


def scan_ports(ip):
    return parse_nmap(run(["nmap", "-Pn", "-n", "-p-", "--min-rate", "1000", "-oX", "-", ip], 600))


def scan_services(ip, ports):
    wanted = ",".join(str(p["port"]) for p in ports)
    return parse_nmap(run(["nmap", "-Pn", "-n", "-sV", "-p", wanted, "-oX", "-", ip], 300))


# ---------- stage 3: ask the port itself if it speaks HTTP ----------

def fetch(ip, port, path="/", method="GET", host=None):
    con = http.client.HTTPConnection(ip, port, timeout=8)
    try:
        con.request(method, path, headers={"Host": host or ip, "User-Agent": "cyber-range-recon"})
        r = con.getresponse()
        return r.status, r.getheaders(), r.read(2_000_000)
    finally:
        con.close()


def web_profile(ip, port, host):
    """Profile a web server, or return None when the port does not speak HTTP."""
    try:
        status, headers, body = fetch(ip, port, host=host)
    except (OSError, http.client.HTTPException):
        return None
    low = {k.lower(): v for k, v in headers}
    title = re.search(rb"<title[^>]*>(.*?)</title>", body, re.I | re.S)
    cookies = [v for k, v in headers if k.lower() == "set-cookie"]
    try:
        allow = dict((k.lower(), v) for k, v in fetch(ip, port, "/", "OPTIONS", host)[1])
        methods = allow.get("allow") or allow.get("access-control-allow-methods", "")
    except (OSError, http.client.HTTPException):
        methods = ""
    return {
        "status": status, "location": low.get("location", ""), "server": low.get("server", ""),
        "title": title.group(1).decode("utf-8", "replace").strip()[:120] if title else "",
        "methods": methods, "cors": low.get("access-control-allow-origin", ""),
        "missing_headers": [h for h in WANTED_HEADERS if h not in low],
        # cookie names only: a session value must never reach a report
        "cookies_without_httponly": sorted({c.split("=")[0] for c in cookies if "httponly" not in c.lower()}),
    }


# ---------- stage 4: content discovery that measures "not found" first ----------

def not_found_filter(ip, port, host):
    """Ask for three paths that cannot exist, and choose the ffuf filter from the replies."""
    replies = [fetch(ip, port, "/" + secrets.token_hex(n), host=host) for n in (6, 11, 17)]
    codes = {r[0] for r in replies}
    sizes = {len(r[2]) for r in replies}
    if codes == {404}:
        return ["-fc", "404"], "honest 404"
    if len(sizes) == 1:
        return ["-fs", str(sizes.pop())], f"soft 404: every unknown path answers {sorted(codes)[0]} with the same size"
    return ["-ac"], "unknown paths vary in size, so ffuf calibrates itself. Check these results by hand"


def discover(ip, port, host, wordlist):
    if not wordlist.is_file():
        raise StageError(f"word list not found: {wordlist}")
    flt, note = not_found_filter(ip, port, host)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "ffuf.json"
        run(["ffuf", "-s", "-u", f"http://{ip}:{port}/FUZZ", "-H", f"Host: {host}", "-w", str(wordlist),
             "-mc", "all", *flt, "-t", "20", "-of", "json", "-o", str(out)], 900)
        found = json.loads(out.read_text(encoding="utf-8"))["results"]
    paths = [{"path": "/" + r["input"]["FUZZ"], "status": r["status"], "size": r["length"]} for r in found]
    for p in paths:                               # is a directory listing its files?
        if p["status"] in (301, 302) or p["status"] == 200:
            try:
                body = fetch(ip, port, p["path"].rstrip("/") + "/", host=host)[2].lower()
                p["listing"] = b"<title>index of" in body or b"listing directory" in body
            except (OSError, http.client.HTTPException, UnicodeError):
                p["listing"] = None                # could not check: not the same as "no"
    return {"filter": " ".join(flt), "why": note, "paths": sorted(paths, key=lambda p: p["path"])}


# ---------- one full run ----------

def describe(wordlist):
    if not wordlist.is_file():
        return f"{wordlist.name} (missing)"
    return f"{wordlist.name} ({len(wordlist.read_bytes().splitlines())} words)"


def scan(target, ip, wordlist):
    data = {"target": target, "ip": ip, "started": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "wordlist": describe(wordlist), "ports": [], "web": {}, "content": {}, "stages": {}}

    def stage(name, job):
        print(f"  {name:<18}", end="", flush=True)
        try:
            result = job()
        except (StageError, OSError, http.client.HTTPException, ET.ParseError, ValueError, KeyError) as err:
            data["stages"][name] = f"failed: {err}"
            print(f"FAILED  {err}")
            return None
        data["stages"][name] = "ok"
        print("ok")
        return result

    ports = stage("ports", lambda: scan_ports(ip))
    data["ports"] = ports or []
    if ports:
        data["ports"] = stage("services", lambda: scan_services(ip, ports)) or ports
    for p in data["ports"]:
        n = str(p["port"])
        profile = web_profile(ip, p["port"], target)
        if profile is None:
            continue
        p["speaks_http"] = True
        data["web"][n] = profile
        data["stages"][f"web:{n}"] = "ok"
        print(f"  {'web:' + n:<18}ok")
        found = stage(f"content:{n}", lambda: discover(ip, p["port"], target, wordlist))
        if found:
            data["content"][n] = found
    return data


# ---------- findings: each one has evidence and a fix ----------

def findings(d):
    out = []

    def add(stage, what, evidence, fix):
        out.append({"stage": stage, "what": what, "evidence": evidence, "fix": fix})

    for n, w in d["web"].items():
        if w["cors"] == "*":
            add(f"web:{n}", "Any website may read this server's answers", f"port {n}: Access-Control-Allow-Origin: *", "List the origins that need access")
        if w["cookies_without_httponly"]:
            add(f"web:{n}", "Scripts can read a cookie", f"port {n}: {', '.join(w['cookies_without_httponly'])} has no HttpOnly", "Set HttpOnly, SameSite and, with HTTPS, Secure")
        if w["missing_headers"]:
            add(f"web:{n}", "Browser protections are missing", f"port {n}: no {', '.join(w['missing_headers'])}", "Send these headers from the web server")
        if re.search(r"\d", w["server"]):
            add(f"web:{n}", "The server tells its version", f"port {n}: {w['server']}", "Apache: ServerTokens Prod. Then patch: hiding is not fixing")
    for n, c in d["content"].items():
        lists = [p["path"] for p in c["paths"] if p.get("listing")]
        if lists:
            add(f"content:{n}", "Folders list their files", f"port {n}: {', '.join(lists)}", "Turn off directory listing (Apache: Options -Indexes)")
        files = [p["path"] for p in c["paths"] if p["status"] == 200 and re.search(r"(\.ini|\.bak|\.sql|\.git\w*|\.env|\.zip)$", p["path"])]
        if files:
            add(f"content:{n}", "A setup or source file is public", f"port {n}: {', '.join(files)}", "Move it out of the web root, or deny it")
    for stage, what, evidence, fix in own_rules(d):
        add(stage, what, evidence, fix)
    return out


def own_rules(d):
    """Your rules live in my_rules.py, so a repo sync never overwrites them."""
    try:
        import my_rules
    except ModuleNotFoundError as err:
        if err.name != "my_rules":
            raise
        return []
    return my_rules.rules(d)


# ---------- report ----------

def safe(text, limit=200):
    """Text from a target is untrusted: no control codes, no HTML, no broken tables, no live links."""
    text = "".join(c if c.isprintable() else " " for c in str(text))[:limit]
    return re.sub(r"([\\`*_|\[\]<>#!])", lambda m: html.escape(m[1]) if m[1] in "<>" else "\\" + m[1], text)


def report(d):
    bad = [f"- **{k}** {safe(v)}" for k, v in d["stages"].items() if v != "ok"]
    out = [f"# Recon report: {safe(d['target'])}", "",
           f"Address {d['ip']} · started {d['started']} · word list {safe(d['wordlist'])}", ""]
    if bad:
        out += ["## Incomplete run", "", "These steps failed, so an empty section below does **not** mean nothing is there.", "", *bad, ""]
    out += ["## Findings", ""]
    rows = findings(d)
    if rows:
        out += ["| Finding | Evidence | Fix |", "| --- | --- | --- |"]
        out += [f"| {safe(f['what'])} | {safe(f['evidence'], 400)} | {safe(f['fix'])} |" for f in rows]
    else:
        out += ["No rule matched. That is not proof the target is safe."]
    out += ["", "## Open ports", "", "| Port | nmap says | Version | Speaks HTTP |", "| --- | --- | --- | --- |"]
    out += [f"| {p['port']}/tcp | {safe(p['service'])}{'' if p['confirmed'] else ' (not confirmed)'} | {safe(p['version']) or '-'} | {'yes' if p.get('speaks_http') else 'no'} |" for p in d["ports"]]
    for n, w in d["web"].items():
        out += ["", f"## Web server on port {n}", "",
                f"- Answer to `/`: {w['status']}" + (f", sends you to {safe(w['location'])}" if w["location"] else ""),
                f"- Title: {safe(w['title']) or '-'}", f"- Server header: {safe(w['server']) or '-'}", f"- Methods: {safe(w['methods']) or 'not stated'}"]
        c = d["content"].get(n)
        if c:
            out += [f"- Unknown paths: {c['why']} (filter `{c['filter']}`)", "", "| Path | Status | Size | Lists files |", "| --- | --- | --- | --- |"]
            out += [f"| {safe(p['path'])} | {p['status']} | {p['size']} | {'yes' if p.get('listing') else ''} |" for p in c["paths"]]
    return "\n".join(out) + "\n"


# ---------- diff ----------

def diff(old, new):
    """What changed. If a step did not finish in both runs, the answer is "unknown", never "gone"."""
    if old["target"] != new["target"]:
        raise ValueError("these runs are for different targets")
    lines, runs = [], (old, new)

    def known(stage):
        """True when both runs can answer. A closed port is an answer: nothing is served there."""
        for r in runs:
            if r["stages"].get(stage) == "ok":
                continue
            closed = ":" in stage and r["stages"].get("ports") == "ok" and int(stage.split(":")[1]) not in [p["port"] for p in r["ports"]]
            nothing_open = stage == "services" and r["stages"].get("ports") == "ok" and not r["ports"]
            if not (closed or nothing_open):
                return False
        return True

    def compare(label, a, b):
        lines.extend(f"+ {label} {k}  {b[k]}" for k in b if k not in a)
        lines.extend(f"- {label} {k}  {a[k]}" for k in a if k not in b)
        lines.extend(f"~ {label} {k}  {a[k]}  ->  {b[k]}" for k in a if k in b and a[k] != b[k])

    def paths(run, n):
        found = run["content"].get(n, {"paths": []})["paths"]
        return {p["path"]: f"{p['status']}" + (" lists files" if p.get("listing") else "") for p in found}

    unknown = {s for r in runs for s in r["stages"] if not known(s)}
    lines += [f"? {s}: unknown, it did not finish in both runs" for s in sorted(unknown)]
    if "ports" not in unknown:
        versions = known("services")
        a, b = ({p["port"]: (p["version"] or p["service"]) if versions else "open" for p in r["ports"]} for r in runs)
        compare("port", a, b)
    if old["wordlist"] != new["wordlist"]:
        lines.append("? content: different word lists, so paths and their findings are not compared")
        unknown |= {s for r in runs for s in r["stages"] if s.startswith("content:")}
    for s in sorted({s for r in runs for s in r["stages"] if s.startswith("content:")} - unknown):
        n = s.split(":")[1]
        compare(f"path:{n}", paths(old, n), paths(new, n))
    a, b = ({f["what"] + " | " + f["evidence"] for f in findings(r) if f["stage"] not in unknown} for r in runs)
    lines += [f"+ finding: {k}" for k in sorted(b - a)] + [f"- finding: {k}" for k in sorted(a - b)]
    return [safe_line(x) for x in lines]


def safe_line(text):
    return "".join(c if c.isprintable() else " " for c in text)


# ---------- command line ----------

def runs_of(target):
    return sorted((LOOT / target).glob("*.json"))


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Recon toolkit for the Cyber-Range lab")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="are the tools and the word list here?")
    s = sub.add_parser("scan", help="scan targets listed in scope.txt")
    s.add_argument("targets", nargs="+")
    s.add_argument("--wordlist", type=Path, default=WORDLIST)
    r = sub.add_parser("report", help="rebuild a Markdown report from a run")
    r.add_argument("run")
    f = sub.add_parser("diff", help="compare the last two runs of a target, or two files")
    f.add_argument("what", nargs="+", metavar="target | old.json new.json")
    a = ap.parse_args(argv)

    if a.cmd == "check":
        ok = True
        for tool in ("nmap", "ffuf"):
            print(f"  {tool:<10}{shutil.which(tool) or 'MISSING'}")
            ok &= bool(shutil.which(tool))
        print(f"  {'words':<10}{WORDLIST if WORDLIST.is_file() else 'MISSING ' + str(WORDLIST)}")
        print(f"  {'scope':<10}{', '.join(sorted(allowed_names()))}")
        return 0 if ok and WORDLIST.is_file() else 1

    if a.cmd == "scan":
        names, todo = allowed_names(), []
        for t in a.targets:                       # check every name before touching any of them
            try:
                todo.append((t.lower(), check_scope(t, names)))
            except PermissionError as err:
                print(f"REFUSED: {err}. Nothing was scanned.")
                return 2
        clean = True
        for target, ip in todo:
            print(f"{target} ({ip})")
            data = scan(target, ip, a.wordlist)
            folder = LOOT / target
            folder.mkdir(parents=True, exist_ok=True)
            stem = folder / datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
            stem.with_suffix(".json").write_text(json.dumps(data, indent=2), encoding="utf-8")
            stem.with_suffix(".md").write_text(report(data), encoding="utf-8")
            clean &= all(v == "ok" for v in data["stages"].values())
            print(f"  {len(data['ports'])} open port(s), {len(findings(data))} finding(s)")
            print(f"  report: {stem.with_suffix('.md').relative_to(HERE.parent)}")
        return 0 if clean else 1

    if a.cmd == "report":
        print(report(load(a.run)), end="")
        return 0

    pair = a.what if len(a.what) == 2 else runs_of(a.what[0].lower())[-2:] if a.what[0].lower() in allowed_names() else []
    if len(pair) != 2:
        print("Need two runs to compare. Scan the target twice first.")
        return 2
    print(f"old: {Path(pair[0]).name}\nnew: {Path(pair[1]).name}")
    print("\n".join(diff(load(pair[0]), load(pair[1]))) or "No change.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
