import unittest
from analyze_aisu_loopback_receipt_exact_bytes import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_matching_length_not_payload(self):
        for r in cases()[1:]:
            self.assertTrue(evaluate(r)["metadata"])
            self.assertFalse(evaluate(r)["observed"])
