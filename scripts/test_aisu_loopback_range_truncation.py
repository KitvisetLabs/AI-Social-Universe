import unittest
from analyze_aisu_loopback_range_truncation import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_truncated_range_with_correct_metadata(self):
        got=evaluate({"variant":"short"})
        self.assertTrue(got["metadata"])
        self.assertTrue(got["truncated"])
        self.assertFalse(got["partial_observed"])
        self.assertFalse(got["authority"])
