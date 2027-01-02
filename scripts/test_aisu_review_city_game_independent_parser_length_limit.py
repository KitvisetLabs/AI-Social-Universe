import unittest
from analyze_aisu_review_city_game_independent_parser_length_limit import load,analyze,parse
class Controls(unittest.TestCase):
    def test_exact(self):
        f=load()
        self.assertEqual(analyze(f),f["expected"])
        self.assertEqual(f["expected"]["matched"],1)
        self.assertEqual(parse("TYPED-SCOPE/1:679:"+"a"*679),679)
        self.assertIsNone(parse("TYPED-SCOPE/1:681:"+"a"*681))
        for k,v in f.items():
            if k.startswith("actual_") or k=="peace_efficacy": self.assertIsNone(v)
