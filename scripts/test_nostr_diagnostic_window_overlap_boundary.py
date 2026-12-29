import unittest
from analyze_nostr_diagnostic_window_overlap_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_touch_not_overlap(self):
        self.assertIsNone(evaluate(cases()[2])["review_diagnostic"])
