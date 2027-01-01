import unittest
from analyze_nostr_neutral_receipt_stale_output import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_same_bytes_not_fresh(self):
        stale=evaluate(cases()[0])
        fresh=evaluate(cases()[1])
        self.assertTrue(stale["exists"] and fresh["exists"])
        self.assertNotEqual(stale["current"],fresh["current"])
