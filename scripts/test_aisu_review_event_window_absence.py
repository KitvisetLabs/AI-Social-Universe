import unittest
from analyze_aisu_review_event_window_absence import cases,evaluate
class Tests(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expected"])
    def test_counts(self):
        results=[evaluate(r) for r in cases()]
        self.assertEqual(sum(x["pair"] for x in results),4)
        self.assertEqual(sum(x["review"] for x in results),2)
        self.assertFalse(any(x["actual_authority"] for x in results))
