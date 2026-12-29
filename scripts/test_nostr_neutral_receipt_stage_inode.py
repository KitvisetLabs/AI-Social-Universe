import unittest
from analyze_nostr_neutral_receipt_stage_inode import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_equal_replacement_fails(self):
        self.assertTrue(evaluate(cases()[1])["same_bytes"])
        self.assertFalse(evaluate(cases()[1])["published"])
