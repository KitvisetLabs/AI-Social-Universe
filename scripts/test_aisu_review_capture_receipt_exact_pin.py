import unittest
from analyze_aisu_review_capture_receipt_exact_pin import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_corelabel_not_pass(self):
        r=evaluate(cases()[2])
        self.assertTrue(r["local_digest"])
        self.assertFalse(r["wrapper_pin"])
