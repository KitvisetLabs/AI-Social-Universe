import unittest
from analyze_aisu_review_city_game_independent_edge_context_chain import load, analyze
class Controls(unittest.TestCase):
    def test_expected(self):
        f=load()
        self.assertEqual(analyze(f),f["expected"])
        self.assertEqual(f["expected"]["matched"],1)
        self.assertEqual(f["expected"]["held"],11)
        for k,v in f.items():
            if k.startswith("actual_") or k=="peace_efficacy":
                self.assertIsNone(v)
