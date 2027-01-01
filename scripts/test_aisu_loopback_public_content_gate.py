import unittest
from analyze_aisu_loopback_public_content_gate import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_negative_no_application_reads(self):
        for r in cases()[1:]:
            self.assertEqual(evaluate(r)["reads"],0)
