import unittest
from analyze_aisu_review_missing_field_policy_scope import analyze,load

class TestMissing(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True))
        self.assertEqual(a["co_missing_payload"],(True,True,False))
        self.assertEqual(a["co_null_payload"],(True,True,False))
        self.assertEqual(a["co_extra_field"],(True,True,False))
        self.assertEqual(a["wrong_label"],(True,False,False))
        self.assertEqual(a["missing_witness"],(False,False,False))
        self.assertEqual(sum(v[2] for v in a.values()),1)
