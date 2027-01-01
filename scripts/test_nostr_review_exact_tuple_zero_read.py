import unittest
from analyze_nostr_review_exact_tuple_zero_read import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_wrong_scope_no_invocation(self):
        from unittest.mock import patch
        with patch("analyze_nostr_review_exact_tuple_zero_read.sequential",side_effect=AssertionError("unexpected access")):
            for r in cases()[1:]:self.assertEqual(evaluate(r)["private_test_reads"],0)
