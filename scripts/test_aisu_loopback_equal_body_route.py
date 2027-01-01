import unittest
from analyze_aisu_loopback_equal_body_route import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_equal_body_not_target(self):
        self.assertTrue(evaluate(cases()[2])["bytes"])
        self.assertFalse(evaluate(cases()[2])["observed"])
