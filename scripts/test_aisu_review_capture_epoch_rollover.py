import unittest
from analyze_aisu_review_capture_epoch_rollover import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_rollover_lower_tick(self):
        self.assertTrue(evaluate(cases()[0])["exact_transition"])
        self.assertFalse(evaluate(cases()[2])["exact_transition"])
