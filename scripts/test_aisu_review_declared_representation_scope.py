import unittest
from analyze_aisu_review_declared_representation_scope import analyze,load

class TestMode(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["raw_exact"],(True,True))
        self.assertEqual(a["semantic_reordered"],(True,True))
        self.assertEqual(a["co_downgrade"],(True,False))
        self.assertEqual(a["raw_reordered"],(False,False))
        self.assertEqual(a["duplicate_key"],(False,False))
        self.assertEqual(a["raw_missing"],(False,False))
        self.assertEqual(sum(v[1] for v in a.values()),2)
