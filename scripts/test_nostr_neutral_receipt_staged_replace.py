import unittest
from analyze_nostr_neutral_receipt_staged_replace import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_after_not_current(self):
        x=evaluate(cases()[2])
        self.assertTrue(x["exact"])
        self.assertFalse(x["current"])
