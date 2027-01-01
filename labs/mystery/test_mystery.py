#!/usr/bin/env python3
"""SPOILER: the answers are in here too.   python3 labs/mystery/test_mystery.py"""
import unittest

import box
import check_flags


class Mystery(unittest.TestCase):
    def ask(self, community=b"public", oid=box.SYSTEM + b"\x01\x00", kind=0xA0):
        t = box.tlv
        pdu = t(2, b"\x07") + t(2, b"\x00") + t(2, b"\x00") + t(0x30, t(0x30, t(6, oid) + b"\x05\x00"))
        return box.answer(t(0x30, t(2, b"\x00") + t(4, community) + t(kind, pdu)))

    def test_the_checker_knows_every_flag(self):
        self.assertEqual(len(check_flags.score([box.flag(k) for k in box._F])), 5)
        self.assertEqual(check_flags.score(["CR{wrong}"]), set())

    def test_snmp_answers_public_only(self):
        self.assertIn(box.flag("snmp").encode(), self.ask())
        self.assertIsNone(self.ask(b"secret"))

    def test_snmp_get_next_walks_forward(self):
        self.assertIn(b"northgate-gw", self.ask(oid=box.SYSTEM + b"\x03\x00", kind=0xA1))

    def test_bad_packets_do_not_crash_the_agent(self):
        for junk in (b"", b"0", b"\x30\x84\xff\xff\xff\xff", b"A" * 40):
            try:
                box.answer(junk)
            except (ValueError, IndexError, OverflowError):
                pass


if __name__ == "__main__":
    unittest.main()
