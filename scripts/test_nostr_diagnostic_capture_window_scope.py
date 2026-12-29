import unittest
from analyze_nostr_diagnostic_capture_window_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_stale_pair(self):
        self.assertIsNone(evaluate(cases()[1])["review_diagnostic"])
