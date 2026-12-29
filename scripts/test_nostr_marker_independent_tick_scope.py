import unittest
from analyze_nostr_marker_independent_tick_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_prior(self):
        from unittest.mock import patch
        for r in cases()[1:]:
            with patch("analyze_nostr_marker_independent_tick_scope.prior",side_effect=AssertionError("unpermitted fixture invocation")):
                self.assertEqual(evaluate(r),r["expect"])
