import unittest
from analyze_aisu_loopback_redirect_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_followup(self):
        self.assertEqual(evaluate(cases()[1])["followups"],0)
        self.assertFalse(evaluate(cases()[0])["authority"])
