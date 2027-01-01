import unittest
from analyze_nostr_review_revocation_persistence import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_false_final(self):
        r=cases()[0].copy();r["final"]=False
        self.assertEqual(evaluate(r),{"state":"hold","authority":False})
