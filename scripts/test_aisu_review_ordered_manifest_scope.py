import unittest
from analyze_aisu_review_ordered_manifest_scope import analyze,load

class TestScope(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["ordered_exact"],(True,True))
        self.assertEqual(a["ordered_reversed"],(False,False))
        self.assertEqual(a["unordered_reversed"],(True,True))
        self.assertEqual(a["co_mode_downgrade"],(True,False))
        self.assertEqual(a["wrong_mapping"],(False,False))
        self.assertEqual(a["missing"],(False,False))
        self.assertEqual(sum(v[0] for v in a.values()),3)
        self.assertEqual(sum(v[1] for v in a.values()),2)
