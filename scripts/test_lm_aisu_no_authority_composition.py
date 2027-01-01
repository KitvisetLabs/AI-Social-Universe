import unittest
from analyze_lm_aisu_no_authority_composition import cases,evaluate,authority_flags

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_no_authority(self):
        self.assertEqual(set(authority_flags().values()),{False})
