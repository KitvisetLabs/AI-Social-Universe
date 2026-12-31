import unittest
from analyze_aisu_review_signed_zero_witness_scope import analyze
class TestSignedWitness(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(loose_pair=6,raw_pair=4,default_negative_pair=2,float_negative_pair=4,decimal_negative_pair=4,canonical_pair=1))
