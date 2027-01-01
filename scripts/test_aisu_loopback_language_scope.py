import unittest
from analyze_aisu_loopback_language_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_equal_bytes_other_language_not_expected_evidence(self):
        got=evaluate({"request_lang":"en","response_lang":"en"})
        self.assertTrue(got["same_bytes"])
        self.assertFalse(got["observed"])
        self.assertFalse(got["authority"])
