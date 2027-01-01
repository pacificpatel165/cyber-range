#!/usr/bin/env python3
"""Offline tests.   python3 osint-defense/test_osint.py      (the metadata tests are skipped without exiftool)"""
import io
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path += [str(HERE), str(HERE.parent / "labs" / "paper-trail")]
import case
import mail_check
import metadata_gate
import phish_triage
import repo_leaks

S = HERE / "samples"
R = "realmail" + "." + "zz"                              # split, so the checker does not find it in its own tests
TRUST = ["northgate.example", "cloudbox.example", "papermills.example"]


class Repo(unittest.TestCase):
    def test_people_secrets_and_harmless_addresses(self):
        key = "gh" + "p_" + "a" * 36                      # built here, so this file holds no token
        patch = f"+++ b/app.py\n+token = '{key}'\n+mail me: some.person@{R}\n+x@users.noreply.github.com a@b.example git@github.com\n-old@{R}\n"
        people, found = repo_leaks.look(f"p@{R} p@{R}\np@{R} q@users.noreply.github.com", patch)
        self.assertEqual(people[f"p@{R}"], 2)
        self.assertEqual({k for k, _ in found}, {"GitHub token", "email"})
        self.assertEqual(len(found), 2)

    def test_a_database_login_is_not_called_an_email(self):
        link = "postgres" + "ql://app:" + "Sup3rS3cret@db.host" + ".zz/main"     # split, like the key above
        _, found = repo_leaks.look("", f"+++ b/DEPLOY.md\n+DATABASE_URL={link}\n+DATABASE_URL=postgresql://app:${{PW}}@db.host.zz/main\n")
        self.assertEqual(list(found), [("login in link", "Sup3rS3cret@db.host.zz")])
        self.assertEqual(repo_leaks.mask("Sup3rS3cret@db.host.zz"), "Su***@db.host.zz")

    def test_names_that_only_look_like_addresses(self):
        for text in ("aes256-gcm@openssh.com", "curve25519-sha256@libssh.org", "nasa-logo@2x.png", "noreply@github.com"):
            self.assertFalse(repo_leaks.personal(text), text)
        self.assertTrue(repo_leaks.personal(f"reply@{R}"))

    def test_values_are_masked(self):
        self.assertEqual(repo_leaks.mask(f"someone@{R}"), f"so***@{R}")
        self.assertNotIn("secretpart", repo_leaks.mask("gsk_secretpart"))


class Mail(unittest.TestCase):
    def levels(self, name):
        return [r[0] for r in mail_check.check("northgate.example", mail_check.from_zone(S / name))]

    def test_weak_and_strong(self):
        self.assertIn("bad", self.levels("zone-weak.txt"))
        self.assertFalse({"bad", "weak"} & set(self.levels("zone-strong.txt")))

    def test_bad_spf_shapes(self):
        def spf(*records):
            rows = mail_check.check("a.example", lambda n, k: list(records) if (n, k) == ("a.example", "TXT") else [])
            return [t for level, t, _ in rows if "SPF" in t and level in ("bad", "weak")]
        self.assertTrue(spf("v=spf1 +all")); self.assertTrue(spf("v=spf1 a -all", "v=spf1 -all")); self.assertTrue(spf())
        self.assertTrue(spf("v=spf1 " + " ".join(f"include:x{i}.example" for i in range(11)) + " -all"))
        self.assertFalse(spf("v=spf1 -all"))

    def test_a_dns_failure_is_not_an_empty_answer(self):
        self.assertEqual(mail_check.parse_dig(";; ->>HEADER<<- status: NXDOMAIN", "TXT"), [])
        for text in ("", ";; ->>HEADER<<- status: SERVFAIL", ";; connection timed out"):
            with self.assertRaises(RuntimeError):
                mail_check.parse_dig(text, "TXT")
        with self.assertRaises(RuntimeError):
            mail_check.parse_dig(";; status: NXDOMAIN", "MX", must_exist=True)
        self.assertEqual(mail_check.parse_dig(';; status: NOERROR\na.example. 60 IN TXT "v=spf1 " "-all"', "TXT"), ["v=spf1 -all"])


class Phish(unittest.TestCase):
    def result(self, n, server="mx.northgate.example"):
        signs = phish_triage.triage((S / f"mail-{n}.eml").read_bytes(), TRUST, server)[2]
        return phish_triage.verdict(signs), " ".join(signs)

    def test_the_six_samples(self):
        want = {1: "LIKELY", 2: "no warning", 3: "LIKELY", 4: "no warning", 5: "CHECK", 6: "LIKELY"}
        for n, start in want.items():
            self.assertTrue(self.result(n)[0].startswith(start), (n, self.result(n)))

    def test_a_forged_result_header_is_ignored(self):
        raw = b"Authentication-Results: evil.example; spf=pass; dmarc=pass\nFrom: a@northgate.example\nSubject: x\n\nhi"
        self.assertIn("no check result from your own mail server", phish_triage.triage(raw, TRUST, "mx.northgate.example")[2])

    def test_lookalikes(self):
        for bad in ("northqate.example", "northgate.example.evil.example", "login-northgate.example", "n0rthgate.example"):
            self.assertEqual(phish_triage.lookalike(bad, TRUST), "northgate.example", bad)
        for good in ("northgate.example", "mail.northgate.example", "gardenshop.example"):
            self.assertIsNone(phish_triage.lookalike(good, TRUST), good)


@unittest.skipUnless(shutil.which("exiftool"), "exiftool is not installed here")
class Metadata(unittest.TestCase):
    def test_finds_cleans_and_keeps_the_original(self):
        photo = S / "new-warehouse.jpg"
        before = photo.read_bytes()
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            self.assertEqual(metadata_gate.main([str(photo)]), 1)
            self.assertEqual(metadata_gate.main(["--clean", tmp, str(photo)]), 0)
            self.assertEqual(metadata_gate.main([tmp]), 0)
            self.assertEqual(metadata_gate.main([str(S / "price-list.docx")]), 1)
        self.assertEqual(photo.read_bytes(), before)


class Case(unittest.TestCase):
    def test_answers_and_count(self):
        folder = HERE.parent / "labs" / "paper-trail" / "northgate"
        self.assertTrue(all(where for _, where in case.left(folder)))
        self.assertTrue(case.right(1, "FortressGate VPN, version 9.1")); self.assertTrue(case.right(7, r"\\FS-DEL-02"))
        self.assertFalse(case.right(4, "reject"))


if __name__ == "__main__":
    unittest.main()
