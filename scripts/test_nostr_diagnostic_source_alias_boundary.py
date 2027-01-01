import unittest
from analyze_nostr_diagnostic_source_alias_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_same_public(self):
        self.assertEqual(len({str(evaluate(r)["public"]) for r in cases()}),1)
