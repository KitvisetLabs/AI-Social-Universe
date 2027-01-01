import unittest
from analyze_aisu_loopback_equal_body_origin import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_identical_receipt_not_origin(self):
        self.assertTrue(evaluate(cases()[1])["bytes_match"])
        self.assertFalse(evaluate(cases()[1])["observed"])
