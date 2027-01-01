import unittest
from analyze_aisu_review_numeric_representation_scope import analyze,load

class TestNumeric(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["canonical_int"],(True,True,True,True))
        self.assertEqual(a["co_neg_zero"],(True,True,True,False))
        self.assertEqual(a["co_decimal"],(True,True,False,False))
        self.assertEqual(a["co_exp"],(True,True,False,False))
        self.assertEqual(a["co_bool"],(True,True,False,False))
        self.assertEqual(a["witness_negative_zero"],(False,True,True,False))
        self.assertEqual(sum(v[3] for v in a.values()),1)
