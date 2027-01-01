import unittest
from analyze_aisu_loopback_range_metadata import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_equal_payload_wrong_total(self):
        got=evaluate({"header":"bytes 0-4/36"})
        self.assertTrue(got["same_bytes"])
        self.assertFalse(got["partial_observed"])
        self.assertFalse(got["authority"])
