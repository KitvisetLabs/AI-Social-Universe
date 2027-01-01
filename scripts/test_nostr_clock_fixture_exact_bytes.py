import unittest
from analyze_nostr_clock_fixture_exact_bytes import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_negative_no_data(self):
        from unittest.mock import patch
        for r in cases()[1:]:
            with patch("analyze_nostr_clock_fixture_exact_bytes.prior",side_effect=AssertionError("unexpected data invocation")):
                self.assertEqual(evaluate(r),r["expect"])
