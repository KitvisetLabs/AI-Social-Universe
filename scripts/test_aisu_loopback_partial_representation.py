import unittest
from analyze_aisu_loopback_partial_representation import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_partial_has_no_authority(self):
        got=evaluate({"range":"bytes=0-4"})
        self.assertTrue(got["validator"])
        self.assertFalse(got["complete"])
        self.assertFalse(got["authority"])
