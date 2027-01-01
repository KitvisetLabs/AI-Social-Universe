import unittest
from analyze_nostr_diagnostic_final_scope_recheck import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_all_hold_public(self):
        self.assertEqual(len({str(evaluate(r)["public"]) for r in cases()}),1)
