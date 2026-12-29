import unittest
from analyze_nostr_neutral_receipt_unexpected_failure import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_unexpected_no_publish(self):
        from analyze_nostr_neutral_receipt_unexpected_failure import publish
        from tempfile import TemporaryDirectory
        from pathlib import Path
        with TemporaryDirectory() as d:
            p=Path(d)/"receipt"
            with self.assertRaises(OSError):
                publish(p,"OSError")
            self.assertFalse(p.exists())
