import unittest
from analyze_aisu_review_capture_source_coreplacement import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_coreplacement(self):
        result=evaluate(cases()[1])
        self.assertTrue(result["caller_pin"])
        self.assertFalse(result["retained_pin"])
