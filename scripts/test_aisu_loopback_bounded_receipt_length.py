import unittest
from analyze_aisu_loopback_bounded_receipt_length import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_declared_length_not_actual(self):
        self.assertTrue(evaluate(cases()[4])["incomplete"])
        self.assertFalse(evaluate(cases()[4])["observed"])
