#!/usr/bin/env python3
"""Offline tests.   python3 reporting-kit/test_cvss.py"""
import unittest

import cvss


class Cvss(unittest.TestCase):
    def test_known_scores(self):
        for vector, wanted in {
            "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H": 9.8,
            "AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H": 10.0,
            "AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N": 6.1,
            "AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H": 7.8,
            "AV:N/AC:L/PR:L/UI:N/S:C/C:L/I:L/A:N": 6.4,
            "AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:N": 5.9,
            "AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N": 5.3,
            "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N": 7.5,
            "AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N": 0.0,
        }.items():
            self.assertEqual(cvss.score(cvss.parse(vector)), wanted, vector)

    def test_words(self):
        self.assertEqual([cvss.word(s) for s in (0, .1, 3.9, 4, 6.9, 7, 8.9, 9, 10)],
                         ["None", "Low", "Low", "Medium", "Medium", "High", "High", "Critical", "Critical"])

    def test_bad_input_is_refused(self):
        good = "AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N"
        cvss.parse("CVSS:3.1/" + good)
        for bad in ("", "AV:N", good + "/AV:N", good.replace("AV:N", "AV:X"), "CVSS:4.0/" + good):
            with self.assertRaises(ValueError):
                cvss.parse(bad)


if __name__ == "__main__":
    unittest.main()
