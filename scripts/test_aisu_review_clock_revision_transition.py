import unittest
from analyze_aisu_review_clock_revision_transition import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_reverse_fails(self):
        row=cases()[1]
        self.assertTrue(evaluate(row)["local"])
        self.assertFalse(evaluate(row)["transition_pin"])
