import unittest
from analyze_nostr_public_neutral_witness_projection import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_neutral(self):
        rows=cases()[1:]
        self.assertEqual(len({str(evaluate(r)) for r in rows}),1)
        for r in cases():
            self.assertEqual(set(evaluate(r)),{"status","authority"})
            self.assertNotIn(r["diagnostic"],str(evaluate(r)))
