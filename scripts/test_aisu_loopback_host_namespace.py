import unittest
from analyze_aisu_loopback_host_namespace import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_distinct_port_not_authority(self):
        self.assertFalse(evaluate(cases()[1])["observed"])
        self.assertFalse(evaluate(cases()[0])["authority"])
