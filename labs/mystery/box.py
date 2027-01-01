#!/usr/bin/env python3
"""SPOILER: this file is the answer. Finish the hunt first.

cr-mystery, a small pretend office gateway for Week 11. Python standard library only.
It holds no real data and is reachable only from the lab network.
"""
import base64
import os
import socketserver
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

FIXED = os.environ.get("MYSTERY_FIXED") == "1"
_F = {
    "banner": "Q1J7c2F5X2hlbGxvX2ZpcnN0fQ==",
    "backup": "Q1J7b2xkX2ZpbGVzX3RhbGt9",
    "header": "Q1J7aGVhZGVyc19sZWFrX3Rvb30=",
    "soft404": "Q1J7c2l6ZV9ub3Rfc3RhdHVzfQ==",
    "snmp": "Q1J7cHVibGljX2lzX25vdF9wcml2YXRlfQ==",
}


def flag(name):
    return base64.b64decode(_F[name]).decode()


class Web(BaseHTTPRequestHandler):
    server_version = "NorthGate-httpd/0.9"
    extra = {}

    def version_string(self):
        return self.server_version

    def page(self, path):
        raise NotImplementedError

    def do_GET(self):
        code, text = self.page(self.path.split("?")[0])
        body = text.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8" if text.startswith("<") else "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        for k, v in self.extra.items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    do_HEAD = do_GET

    def log_request(self, code="-", size="-"):        # Apache "combined" format, so who_scanned.py can read it
        when = time.strftime("%d/%b/%Y:%H:%M:%S +0000", time.gmtime())
        agent = self.headers.get("User-Agent", "-") if hasattr(self, "headers") else "-"    # a broken request has none
        line = f'{self.client_address[0]} - - [{when}] "{self.requestline}" {int(code)} - "-" "{agent}"'
        print("".join(c if c.isprintable() else "?" for c in line), flush=True)

    def log_message(self, *args):
        pass


class Portal(Web):
    """An ordinary site with honest 404s."""
    extra = {} if FIXED else {"X-Debug-Build": flag("header")}

    def page(self, path):
        if path == "/":
            return 200, "<html><title>NorthGate office gateway</title><h1>NorthGate</h1><p>Nothing to see here.</p></html>"
        if path == "/robots.txt":
            return 200, "User-agent: *\n" + ("" if FIXED else "Disallow: /old/\n")
        if path in ("/old", "/old/"):
            if FIXED:
                return 403, "<html><title>403 Forbidden</title></html>"
            return 200, "<html><title>Index of /old</title><h1>Index of /old</h1><a href='/old/site.conf.bak'>site.conf.bak</a></html>"
        if path == "/old/site.conf.bak":              # still served in the "fixed" version, on purpose
            return 200, f"# NorthGate site settings, old copy\nadmin_user = operator\nnote = {flag('backup')}\n"
        return 404, "<html><title>404 Not Found</title></html>"


class Panel(Web):
    """A single-page app: every unknown path answers 200 with the same page."""

    def page(self, path):
        if path in ("/internal", "/internal/"):
            if FIXED:
                return 401, "<html><title>Sign in</title></html>"
            return 200, f"<html><title>Internal notes</title><p>{flag('soft404')}</p><p>Move this behind a login.</p></html>"
        return 200, "<html><title>NorthGate panel</title><div id='app'></div>" + "<!-- panel -->" * 40 + "</html>"


class Greeter(socketserver.BaseRequestHandler):
    """A file service that says too much before you log in."""

    def handle(self):
        self.request.settimeout(20)
        try:
            self.request.sendall(f"220 NorthGate file service 0.9 ready. Build note: {flag('banner')}\r\n".encode())
            while self.request.recv(256):
                self.request.sendall(b"530 Please log in.\r\n")
        except OSError:
            pass


# ---- a tiny SNMP (Simple Network Management Protocol) agent: versions 1 and 2c, read only ----

def tlv(tag, body):
    size = bytes([len(body)]) if len(body) < 128 else bytes([0x81, len(body)])
    return bytes([tag]) + size + body


def read(data, at=0):
    """Return tag, value and the position after it."""
    tag, size, at = data[at], data[at + 1], at + 2
    if size & 0x80:
        n = size & 0x7F
        size, at = int.from_bytes(data[at:at + n], "big"), at + n
    if at + size > len(data):
        raise ValueError("short packet")
    return tag, data[at:at + size], at + size


SYSTEM = bytes.fromhex("2b0601020101")                  # 1.3.6.1.2.1.1
VALUES = [(SYSTEM + b"\x01\x00", tlv(4, f"NorthGate gateway, firmware 2.1. {flag('snmp')}".encode())),
          (SYSTEM + b"\x03\x00", tlv(0x43, (123456).to_bytes(3, "big"))),
          (SYSTEM + b"\x05\x00", tlv(4, b"northgate-gw"))]


def answer(packet):
    _, msg, _ = read(packet)
    _, version, at = read(msg)
    _, community, at = read(msg, at)
    if version not in (b"\x00", b"\x01") or community != b"public":
        return None                                    # a wrong community gets silence, like a real agent
    kind, pdu, _ = read(msg, at)
    _, req, at = read(pdu)
    _, _, at = read(pdu, at)
    _, _, at = read(pdu, at)
    _, binds, _ = read(pdu, at)
    out, at = b"", 0
    while at < len(binds):
        _, bind, at = read(binds, at)
        oid = read(bind)[1]
        if kind == 0xA1:
            hit = next((v for v in VALUES if v[0] > oid), None)
        else:
            hit = next((v for v in VALUES if v[0] == oid), None)
        if hit is None:
            body = tlv(2, req) + tlv(2, b"\x02") + tlv(2, b"\x01") + tlv(0x30, binds)
            break
        out += tlv(0x30, tlv(6, hit[0]) + hit[1])
    else:
        body = tlv(2, req) + tlv(2, b"\x00") + tlv(2, b"\x00") + tlv(0x30, out)
    return tlv(0x30, tlv(2, version) + tlv(4, community) + tlv(0xA2, body))


class Agent(socketserver.BaseRequestHandler):
    def handle(self):
        packet, sock = self.request
        try:
            reply = answer(packet)
        except (ValueError, IndexError, OverflowError):
            return
        if reply:
            sock.sendto(reply, self.client_address)


class HTTP(ThreadingHTTPServer):
    def handle_error(self, request, client_address):   # scanners hang up early: one line, not a traceback
        print("connection ended early:", client_address[0], flush=True)


class TCP(socketserver.ThreadingTCPServer):
    allow_reuse_address = daemon_threads = True


def main():
    host = sys.argv[1] if len(sys.argv) > 1 else "0.0.0.0"
    servers = [HTTP((host, 18080), Portal), HTTP((host, 27080), Panel)]
    if not FIXED:
        servers += [TCP((host, 2121), Greeter), socketserver.ThreadingUDPServer((host, 161), Agent)]
    for s in servers[1:]:
        threading.Thread(target=s.serve_forever, daemon=True).start()
    print("cr-mystery is up", "(fixed version)" if FIXED else "", flush=True)
    servers[0].serve_forever()


if __name__ == "__main__":
    main()
