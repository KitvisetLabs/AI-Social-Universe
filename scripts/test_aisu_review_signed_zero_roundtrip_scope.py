import unittest
from analyze_aisu_review_signed_zero_roundtrip_scope import analyze
class TestSignedZero(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(loose_zero=6,strict_int=2,default_negative_sign=2,float_negative_sign=3,decimal_negative_sign=3,
            default_roundtrip=3,float_roundtrip=2,decimal_roundtrip=4,canonical_bytes=1))
