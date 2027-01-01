import unittest
from analyze_nostr_review_marker_bytes_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_data_invocation(self):
        from unittest.mock import patch
        for r in cases()[1:]:
            with patch("analyze_nostr_review_marker_bytes_scope.prior", side_effect=AssertionError("unexpected data read")):
                self.assertEqual(evaluate(r),r["expect"])
