import unittest
from analyze_aisu_loopback_method_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_head_cannot_override_get_observation(self):
        got=evaluate({"method":"HEAD"})
        self.assertTrue(got["same_metadata"])
        self.assertEqual(got["body_bytes"],0)
        self.assertFalse(got["observed"])
        self.assertFalse(got["authority"])
