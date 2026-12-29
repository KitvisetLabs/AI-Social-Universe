import unittest
from analyze_nostr_diagnostic_static_window_capture_adverse import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_static_label_insufficient(self):
        self.assertIsNone(evaluate(cases()[1])["review_diagnostic"])
