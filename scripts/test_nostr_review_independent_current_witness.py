import unittest
from analyze_nostr_review_independent_current_witness import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_witness(self):
        r=cases()[0].copy();r["witness"]=None
        self.assertEqual(evaluate(r),{"state":"hold","authority":False})
