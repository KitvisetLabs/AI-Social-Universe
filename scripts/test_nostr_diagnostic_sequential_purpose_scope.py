import unittest
from analyze_nostr_diagnostic_sequential_purpose_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_simultaneous_no_read(self):
        self.assertEqual(evaluate(cases()[1])["read_count"],0)
