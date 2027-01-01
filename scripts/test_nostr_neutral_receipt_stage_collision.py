import unittest
from analyze_nostr_neutral_receipt_stage_collision import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_shared_is_not_current(self):
        self.assertFalse(evaluate(cases()[0])["published"])
