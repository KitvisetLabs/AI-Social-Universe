import unittest
from analyze_aisu_review_membership_receipt_lifecycle import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_one_match(self):
        self.assertEqual(sum(evaluate(r)['review_match'] for r in cases()),1)

