import unittest
from analyze_aisu_review_persisted_witness_lifecycle import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_common_restore_holds(self):
        result=evaluate(cases()[2])
        self.assertTrue(result["persisted_match"])
        self.assertFalse(result["neutral_review"])
