import unittest
from analyze_nostr_local_review_ordered_history import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_empty(self):
        r=cases()[0].copy(); r["local"]=[]; r["anchor"]=[]
        self.assertEqual(evaluate(r),{"state":"hold","authority":False})
