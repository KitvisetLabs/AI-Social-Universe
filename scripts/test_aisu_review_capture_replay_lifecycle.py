import unittest
from analyze_aisu_review_capture_replay_lifecycle import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_same_scope_replay(self):
        result=evaluate(cases()[1])
        self.assertTrue(result["scope_match"])
        self.assertTrue(result["local_digest"])
        self.assertFalse(result["review_match"])
