import unittest
from analyze_nostr_local_review_challenge_replay import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_duplicate(self):
        r=cases()[0].copy(); r["seen"]=["a","b","a"]
        self.assertEqual(evaluate(r),{"state":"hold","authority":False})
