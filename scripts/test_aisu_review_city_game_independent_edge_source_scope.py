import unittest
from analyze_aisu_review_city_game_independent_edge_source_scope import load,analyze
class Controls(unittest.TestCase):
    def test_exact(self):
        f=load()
        self.assertEqual(analyze(f),f["expected"])
        self.assertEqual(f["expected"]["matched"],1)
        for k,v in f.items():
            if k.startswith("actual_") or k=="peace_efficacy": self.assertIsNone(v)
