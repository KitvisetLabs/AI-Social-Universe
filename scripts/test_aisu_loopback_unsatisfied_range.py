import unittest
from analyze_aisu_loopback_unsatisfied_range import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_refusal_declared_length_no_receipt_or_retry(self):
        got=evaluate({"range":"bytes=35-35"})
        self.assertEqual(got["declared_total"],35)
        self.assertEqual(got["received"],0)
        self.assertEqual(got["requests"],1)
        self.assertFalse(got["partial_observed"])
        self.assertFalse(got["authority"])
