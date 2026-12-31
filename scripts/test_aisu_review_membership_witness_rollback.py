import unittest
from analyze_aisu_review_membership_witness_rollback import cases, evaluate

class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r), r["expect"])
    def test_distinct_boundaries(self):
        results=[evaluate(r) for r in cases()]
        self.assertEqual(sum(x["local_match"] for x in results),6)
        self.assertEqual(sum(x["pair_match"] for x in results),4)
        self.assertEqual(sum(x["review_match"] for x in results),1)
        self.assertFalse(any(x["actual_authority"] for x in results))
