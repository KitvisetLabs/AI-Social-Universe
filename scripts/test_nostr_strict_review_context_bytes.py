import unittest
from analyze_nostr_strict_review_context_bytes import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_prior(self):
        from unittest.mock import patch
        for r in cases()[1:]:
            with patch("analyze_nostr_strict_review_context_bytes.prior",side_effect=AssertionError("clock/data invoked")):
                self.assertEqual(evaluate(r),r["expect"])
