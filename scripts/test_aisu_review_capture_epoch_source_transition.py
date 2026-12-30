import unittest
from analyze_aisu_review_capture_epoch_source_transition import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_negative_counts(self):
        self.assertEqual(sum(evaluate(r)['transition_match'] for r in cases()),1)

