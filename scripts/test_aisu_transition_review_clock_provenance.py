import unittest
from analyze_aisu_transition_review_clock_provenance import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_same_tick_adverse(self):
        rows=cases()
        self.assertEqual(rows[0]["tick"],rows[1]["tick"])
        self.assertTrue(evaluate(rows[1])["tick_in_window"])
        self.assertFalse(evaluate(rows[1])["match"])
