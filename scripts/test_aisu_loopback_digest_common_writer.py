import unittest
from analyze_aisu_loopback_digest_common_writer import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_two_consistent_digests_not_independence(self):
        got=evaluate({"variant":"rewritten"})
        self.assertTrue(got["content_consistent"])
        self.assertTrue(got["repr_consistent"])
        self.assertFalse(got["expected_digest_match"])
        self.assertFalse(got["observed"])
        self.assertFalse(got["authority"])
