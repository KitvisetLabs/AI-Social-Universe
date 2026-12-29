import unittest
from analyze_nostr_exact_tuple_source_recheck import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_invocation(self):
        from unittest.mock import patch
        for r in cases()[1:]:
            with patch("analyze_nostr_exact_tuple_source_recheck.prior", side_effect=AssertionError("unexpected read")):
                self.assertEqual(evaluate(r),r["expect"])
