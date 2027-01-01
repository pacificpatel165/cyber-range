#!/usr/bin/env python3
"""Offline tests: no nmap, ffuf or range needed.   python3 recon-toolkit/test_recon.py"""
import copy
import io
import threading
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

import recon
import who_scanned

XML = """<nmaprun><host><ports>
<port protocol="tcp" portid="80"><state state="open"/><service name="http" product="Apache httpd" version="2.4.25" method="probed"/></port>
<port protocol="tcp" portid="3000"><state state="open"/><service name="ppp" method="table"/></port>
<port protocol="tcp" portid="22"><state state="closed"/></port></ports></host></nmaprun>"""


class Page(BaseHTTPRequestHandler):
    soft = False

    def do_GET(self):
        code = 200 if self.path == "/" or self.soft else 404
        body = b"<title>Shop | <b>x</b></title>"
        self.send_response(code)
        self.send_header("Set-Cookie", "sid=TOPSECRET; path=/")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def web(soft):
    srv = ThreadingHTTPServer(("127.0.0.1", 0), type("P", (Page,), {"soft": soft}))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def a_run(**change):
    run = {"target": "cr-dvwa", "ip": "172.19.0.4", "started": "t", "wordlist": "common.txt (3 words)",
           "ports": [{"port": 80, "service": "http", "version": "Apache httpd 2.4.25", "confirmed": True, "speaks_http": True}],
           "web": {"80": {"status": 200, "location": "", "server": "Apache", "title": "", "methods": "", "cors": "",
                          "missing_headers": [], "cookies_without_httponly": []}},
           "content": {"80": {"filter": "-fc 404", "why": "honest 404", "paths": [{"path": "/config", "status": 301, "size": 1, "listing": True}]}},
           "stages": {"ports": "ok", "services": "ok", "web:80": "ok", "content:80": "ok"}}
    run = copy.deepcopy(run)
    run.update(change)
    return run


class Scope(unittest.TestCase):
    def test_a_listed_private_name_is_allowed(self):
        self.assertEqual(recon.check_scope("cr-dvwa", {"cr-dvwa"}, lambda n: "172.19.0.4"), "172.19.0.4")

    def test_everything_else_is_refused(self):
        for name in ("example.com", "172.19.0.4", "-iL", "cr-dvwa.example.com", ""):
            with self.assertRaises(PermissionError):
                recon.check_scope(name, {"cr-dvwa"}, lambda n: "172.19.0.4")

    def test_a_listed_name_with_a_public_address_is_refused(self):
        with self.assertRaises(PermissionError):
            recon.check_scope("cr-dvwa", {"cr-dvwa"}, lambda n: "8.8.8.8")

    def test_one_bad_name_stops_the_whole_command(self):
        with mock.patch.object(recon, "scan") as scan, mock.patch("socket.gethostbyname", return_value="172.19.0.4"), redirect_stdout(io.StringIO()):
            self.assertEqual(recon.main(["scan", "cr-dvwa", "example.com"]), 2)
            scan.assert_not_called()


class Reading(unittest.TestCase):
    def test_nmap_open_ports_and_guesses(self):
        ports = recon.parse_nmap(XML)
        self.assertEqual([p["port"] for p in ports], [80, 3000])
        self.assertEqual([p["confirmed"] for p in ports], [True, False])

    def test_a_dead_host_is_an_error_not_an_empty_result(self):
        with self.assertRaises(recon.StageError):
            recon.parse_nmap("<nmaprun/>")

    def test_filter_follows_the_server(self):
        for soft, flag in ((False, "-fc"), (True, "-fs")):
            srv = web(soft)
            self.assertEqual(recon.not_found_filter("127.0.0.1", srv.server_port, "x")[0][0], flag)
            srv.shutdown(); srv.server_close()

    def test_cookie_values_are_never_kept(self):
        srv = web(False)
        profile = recon.web_profile("127.0.0.1", srv.server_port, "x")
        srv.shutdown(); srv.server_close()
        self.assertEqual(profile["cookies_without_httponly"], ["sid"])
        self.assertNotIn("TOPSECRET", str(profile))

    def test_text_from_a_target_cannot_break_the_report(self):
        out = recon.safe("a|b <img src=x>\n\x1b[2J [click](http://bad)")
        self.assertNotIn("\n", out); self.assertNotIn("\x1b", out); self.assertNotIn("<", out)
        self.assertIn("\\|", out); self.assertIn("\\[", out)


class Report(unittest.TestCase):
    def test_a_failed_step_is_shown(self):
        text = recon.report(a_run(content={}, stages={"ports": "ok", "services": "ok", "web:80": "ok", "content:80": "failed: ffuf is not installed"}))
        self.assertIn("Incomplete run", text); self.assertIn("ffuf is not installed", text)


    def test_your_own_rules_are_used(self):
        mine = mock.Mock(rules=lambda d: [("content:80", "Mine", "port 80: x", "fix")])
        with mock.patch.dict("sys.modules", my_rules=mine):
            self.assertIn("| Mine |", recon.report(a_run()))


class Diff(unittest.TestCase):
    def test_same_runs(self):
        self.assertEqual(recon.diff(a_run(), a_run()), [])

    def test_the_fix_shows_up(self):
        fixed = a_run(content={"80": {"filter": "", "why": "", "paths": [{"path": "/config", "status": 301, "size": 1, "listing": False}]}})
        text = "\n".join(recon.diff(a_run(), fixed))
        self.assertIn("~ path:80 /config  301 lists files  ->  301", text)
        self.assertIn("- finding: Folders list their files", text)

    def test_a_failed_step_is_unknown_not_fixed(self):
        for stages in ({"ports": "ok", "services": "ok", "web:80": "ok", "content:80": "failed: x"}, {"ports": "ok", "services": "ok"}):
            text = "\n".join(recon.diff(a_run(), a_run(content={}, web={}, stages=stages)))
            self.assertIn("? content:80: unknown", text)
            self.assertNotIn("- finding", text)

    def test_a_closed_port_really_removes_its_findings(self):
        text = "\n".join(recon.diff(a_run(), a_run(ports=[], web={}, content={}, stages={"ports": "ok"})))
        self.assertNotIn("?", text); self.assertIn("- port 80", text); self.assertIn("- finding: Folders", text)

    def test_different_word_lists_are_not_compared(self):
        text = "\n".join(recon.diff(a_run(), a_run(wordlist="big.txt (9 words)", content={"80": {"filter": "", "why": "", "paths": []}})))
        self.assertIn("different word lists", text); self.assertNotIn("- path", text)


class Defender(unittest.TestCase):
    def log(self, n, code="404"):
        return [f'172.19.0.2 - - [31/Dec/2026:12:00:{i % 60:02d} +0000] "GET /p{i} HTTP/1.1" {code} 200 "-" "Mozilla/5.0"' for i in range(n)]

    def test_a_scan_is_caught_whatever_name_it_sends(self):
        self.assertEqual(who_scanned.suspects(self.log(200)), [("172.19.0.2", "31/Dec/2026:12:00", 200)])

    def test_a_person_is_not(self):
        self.assertEqual(who_scanned.suspects(self.log(5) + self.log(200, "200")), [])


if __name__ == "__main__":
    unittest.main()
