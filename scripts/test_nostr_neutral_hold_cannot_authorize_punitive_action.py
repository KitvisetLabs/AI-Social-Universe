import unittest
from analyze_nostr_neutral_hold_cannot_authorize_punitive_action import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_prior(self):
        from unittest.mock import patch
        for r in cases()[1:]:
            with patch("analyze_nostr_neutral_hold_cannot_authorize_punitive_action.prior",side_effect=AssertionError("unexpected prior")):
                self.assertEqual(evaluate(r),r["expect"])
