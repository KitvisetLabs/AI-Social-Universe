import unittest
from analyze_nostr_scope_before_clock_observations import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_clock_invocation(self):
        from unittest.mock import patch
        for r in cases()[1:]:
            with patch("analyze_nostr_scope_before_clock_observations.prior",side_effect=AssertionError("unexpected clock/data invocation")):
                self.assertEqual(evaluate(r),r["expect"])
