import unittest
from analyze_nostr_diagnostic_purpose_scope_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_transfer(self):
        r=cases()[0].copy();r["request"]="train"
        self.assertIsNone(evaluate(r)["review_diagnostic"])
