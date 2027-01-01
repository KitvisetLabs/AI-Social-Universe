import unittest
from analyze_nostr_review_permission_version_binding import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_unknown_scope(self):
        r=cases()[0].copy(); r["scope"]=None
        self.assertEqual(evaluate(r),{"state":"hold","authority":False})
