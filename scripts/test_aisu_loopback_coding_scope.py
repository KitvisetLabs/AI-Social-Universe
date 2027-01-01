import unittest
from analyze_aisu_loopback_coding_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_decoded_equal_does_not_substitute_raw(self):
        got=evaluate({"coding":"gzip"})
        self.assertTrue(got["decoded_equal"])
        self.assertFalse(got["raw_equal"])
        self.assertFalse(got["observed"])
        self.assertFalse(got["authority"])
