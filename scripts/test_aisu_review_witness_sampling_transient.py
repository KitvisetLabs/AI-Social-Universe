import unittest
from analyze_aisu_review_witness_sampling_transient import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_sample_blind_spot(self):
        missed=evaluate(cases()[1])
        found=evaluate(cases()[2])
        self.assertTrue(missed["sample_match"])
        self.assertFalse(found["sample_match"])
        self.assertEqual(missed["actual_changes"],found["actual_changes"])
