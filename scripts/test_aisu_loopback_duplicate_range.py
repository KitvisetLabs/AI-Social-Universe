import unittest
from analyze_aisu_loopback_duplicate_range import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_duplicate_even_identical_holds(self):
        got=evaluate({"headers":["bytes 0-4/35","bytes 0-4/35"]})
        self.assertEqual(got["read_calls"],0)
        self.assertFalse(got["partial_observed"])
        self.assertFalse(got["authority"])
