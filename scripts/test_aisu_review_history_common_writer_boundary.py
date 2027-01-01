import unittest
from analyze_aisu_review_history_common_writer_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_relabel_does_not_restore_history(self):
        result=evaluate(cases()[3])
        self.assertTrue(result["separate_origin"])
        self.assertTrue(result["byte_match"])
        self.assertFalse(result["neutral_review"])
