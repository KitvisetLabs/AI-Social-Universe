import unittest
from analyze_nostr_review_witness_independence_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_equality_not_independence(self):
        r=cases()[0].copy();r["independent"]=None
        self.assertEqual(evaluate(r),{"state":"hold","authority":False})
