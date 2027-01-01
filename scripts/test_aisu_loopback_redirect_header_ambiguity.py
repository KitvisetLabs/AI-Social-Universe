import unittest
from analyze_aisu_loopback_redirect_header_ambiguity import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_duplicate_identical_still_ambiguous(self):
        self.assertFalse(evaluate(cases()[1])["eligible"])
