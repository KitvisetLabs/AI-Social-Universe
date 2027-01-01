import unittest
from analyze_aisu_review_clock_retained_history import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_corestored_only_local(self):
        row=cases()[1]
        result=evaluate(row)
        self.assertTrue(result["caller_history_match"])
        self.assertFalse(result["retained_history_match"])
