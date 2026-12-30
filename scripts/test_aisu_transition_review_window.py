import unittest
from analyze_aisu_transition_review_window import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_authority(self):
        self.assertTrue(all(not evaluate(r)["authority"] for r in cases()))
