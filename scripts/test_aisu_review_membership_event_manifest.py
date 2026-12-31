import unittest
from analyze_aisu_review_membership_event_manifest import cases,evaluate
class Tests(unittest.TestCase):
    def test_all(self):
        for r in cases():
            with self.subTest(case=r["id"]): self.assertEqual(evaluate(r),r["expected"])
    def test_counts(self):
        results=[evaluate(r) for r in cases()]
        self.assertEqual(sum(r["endpoint_match"] for r in results),5)
        self.assertEqual(sum(r["pair"] for r in results),5)
        self.assertEqual(sum(r["manifest_match"] for r in results),1)
        self.assertFalse(any(r["actual_authority"] for r in results))
