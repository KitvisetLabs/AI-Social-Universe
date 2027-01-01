import unittest
from analyze_aisu_review_sample_timestamp_provenance import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_digest_does_not_bind_capture_position(self):
        result=evaluate(cases()[1])
        self.assertTrue(result["local_digest"])
        self.assertTrue(result["tick_match"])
        self.assertFalse(result["review_match"])
