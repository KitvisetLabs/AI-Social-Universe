import unittest
from analyze_aisu_loopback_if_range_semantics import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_fallback_is_not_partial_or_permission(self):
        got=evaluate({"tag":'"fixture-old"'})
        self.assertTrue(got["full_bytes"])
        self.assertFalse(got["partial_scope"])
        self.assertEqual(got["requests"],1)
        self.assertFalse(got["authority"])
