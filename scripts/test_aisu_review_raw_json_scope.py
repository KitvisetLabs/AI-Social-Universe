import unittest
from analyze_aisu_review_raw_json_scope import analyze,load

class TestBytes(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True,True))
        self.assertEqual(a["co_reordered"],(True,True,True,False))
        self.assertEqual(a["co_whitespace"],(True,True,True,False))
        self.assertEqual(a["co_wrong_value"],(True,False,False,False))
        self.assertEqual(a["co_duplicate_key"],(True,True,False,False))
        self.assertEqual(a["witness_reordered"],(False,True,True,False))
        self.assertEqual(sum(v[3] for v in a.values()),1)
