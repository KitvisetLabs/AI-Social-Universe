import unittest
from analyze_nostr_review_time_content_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_unknown_final(self):
        r=cases()[0].copy();r["final"]=None
        self.assertEqual(evaluate(r),{"state":"hold","authority":False})
