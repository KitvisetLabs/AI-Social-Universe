import unittest
from analyze_aisu_loopback_relative_redirect_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_userinfo_is_not_eligible(self):
        self.assertFalse(evaluate(cases()[2])["eligible"])
