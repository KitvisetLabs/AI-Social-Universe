import unittest
from analyze_nostr_neutral_receipt_stage_terminal import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_equal_bytes_not_origin(self):
        self.assertFalse(evaluate(cases()[2])["origin_verified"])
        self.assertFalse(evaluate(cases()[1])["published"])
