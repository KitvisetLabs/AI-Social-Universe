import unittest
from analyze_aisu_loopback_range_overlap import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_matching_tag_not_sufficient(self):
        got=evaluate({"variant":"conflict"})
        self.assertTrue(got["version_match"])
        self.assertFalse(got["synthetic_consistency"])
        self.assertFalse(got["authority"])
