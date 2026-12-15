import os
import subprocess
import sys
import tempfile
import unittest

import main

EXPECTED = "Deployed to prod at 4:59 on Friday. By 10pm I was waving at the ceiling to keep the lights on."
HERE = os.path.dirname(os.path.abspath(__file__))


def run_main(path):
    env = dict(os.environ, ENTRY_OUTPUT=path)
    return subprocess.run(
        [sys.executable, os.path.join(HERE, "main.py")],
        env=env, capture_output=True, text=True, check=True,
    )


class TestEntry(unittest.TestCase):
    def test_exact_text(self):
        self.assertEqual(main.LINE, EXPECTED)

    def test_gate(self):
        self.assertTrue(1 <= len(main.LINE) <= 140)
        self.assertEqual(main.validate(main.LINE), main.LINE)
        self.assertNotIn("\n", main.LINE)

    def test_anchors_in_first_8_words(self):
        first8 = " ".join(main.LINE.split()[:8]).lower()
        self.assertIn("prod", first8)
        self.assertIn("friday", first8)
        self.assertTrue(main.LINE.endswith("keep the lights on."))

    def test_stock_absent(self):
        low = main.LINE.lower()
        for phrase in ("debug", "weekend", "never deploy", "rollback", "roll back",
                       "pager", "on-call", "on call", "staging"):
            self.assertNotIn(phrase, low)

    def test_rejects_bad(self):
        for bad in ("", "x" * 141, "two\nlines", " padded", 42):
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_output_bytes_deterministic(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = os.path.join(d, "a.txt"), os.path.join(d, "b.txt")
            out = run_main(a)
            run_main(b)
            with open(a, "rb") as fa, open(b, "rb") as fb:
                da, db = fa.read(), fb.read()
            self.assertEqual(da, db)
            self.assertEqual(da, EXPECTED.encode("utf-8"))
            self.assertFalse(da.endswith(b"\n"))
            self.assertEqual(out.stdout.strip(), EXPECTED)


if __name__ == "__main__":
    unittest.main()
