import unittest
from analyze_nostr_diagnostic_minimum_disclosure_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_raw_detail_and_public_invariance(self):
        self.assertEqual(len({str(evaluate(r)["public"]) for r in cases()}),1)
        for r in cases():
            self.assertNotIn(r["private_detail"],str(evaluate(r)))
