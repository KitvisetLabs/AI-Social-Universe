import unittest
from analyze_nostr_neutral_receipt_partial_write import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_complete_bytes_still_not_current(self):
        self.assertTrue(evaluate(cases()[2])["exact"])
        self.assertFalse(evaluate(cases()[2])["current"])
