import unittest
from analyze_nostr_diagnostic_nonatomic_capture_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_adverse(self):
        out=evaluate(cases()[1]);self.assertTrue(out["sequential_match"]);self.assertFalse(out["joint_observed"]);self.assertIsNone(out["review_diagnostic"])
