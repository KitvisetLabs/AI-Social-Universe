import unittest
from analyze_aisu_loopback_digest_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_partial_claim_not_full_verification(self):
        got=evaluate({"variant":"partial"})
        self.assertTrue(got["repr_claim_match"])
        self.assertTrue(got["partial_verified"])
        self.assertFalse(got["full_verified"])
        self.assertFalse(got["authority"])
