import unittest
from analyze_aisu_loopback_range_read_timeout import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_timeout_never_retries_or_authorizes(self):
        got=evaluate({"delay":True})
        self.assertTrue(got["timeout"])
        self.assertEqual(got["requests"],1)
        self.assertFalse(got["partial_observed"])
        self.assertFalse(got["authority"])
