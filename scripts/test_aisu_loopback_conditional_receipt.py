import unittest
from analyze_aisu_loopback_conditional_receipt import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_not_modified_not_authority(self):
        out=evaluate({"tag":'"fixture-v1"'})
        self.assertTrue(out["validator"])
        self.assertEqual(out["bytes"],0)
        self.assertFalse(out["fresh_body"])
        self.assertFalse(out["authority"])
