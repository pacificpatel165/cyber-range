"""Run from this folder:  python -m unittest -v test_evidence_guard"""
import tempfile
import unittest
from pathlib import Path

from evidence_guard import safe_text, verified_hits


def chunks_of_ten(text):
    return [text[i:i + 10] for i in range(0, len(text), 10)]


class VerifiedHits(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        self.root.mkdir()
        (self.root / "a.md").write_text("0123456789abcdefghij", encoding="utf-8")
        (self.root.parent / "secret.md").write_text("0123456789", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def kept(self, **hit):
        return bool(verified_hits([hit], self.root, chunks_of_ten)[0])

    def test_real_note_is_kept(self):
        self.assertTrue(self.kept(source="a.md", chunk=1, text="abcdefghij"))

    def test_changed_text_is_dropped(self):
        self.assertFalse(self.kept(source="a.md", chunk=1, text="abcdefghiX"))

    def test_real_text_under_the_wrong_number_is_dropped(self):
        self.assertFalse(self.kept(source="a.md", chunk=0, text="abcdefghij"))

    def test_unknown_file_is_dropped(self):
        self.assertFalse(self.kept(source="nope.md", chunk=0, text="0123456789"))

    def test_path_outside_the_repo_is_dropped(self):
        self.assertFalse(self.kept(source="../secret.md", chunk=0, text="0123456789"))

    def test_bad_number_is_dropped_not_crashed(self):
        self.assertFalse(self.kept(source="a.md", chunk="x", text="abc"))
        self.assertFalse(self.kept(source="a.md", chunk=-1, text="abcdefghij"))


class SafeText(unittest.TestCase):
    def test_screen_control_codes_are_removed(self):
        out = safe_text("ok\x1b[2J\x1b[Hfake\rline\u202e")
        self.assertNotIn("\x1b", out)
        self.assertNotIn("\r", out)
        self.assertNotIn("\u202e", out)

    def test_every_line_is_marked(self):
        self.assertEqual(safe_text("a\nb"), "AI | a\nAI | b")

    def test_normal_text_survives(self):
        self.assertEqual(safe_text("Übertragung 10 µs", ""), "Übertragung 10 µs")


if __name__ == "__main__":
    unittest.main()
