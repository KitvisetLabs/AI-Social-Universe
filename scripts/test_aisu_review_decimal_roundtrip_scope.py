import unittest
from analyze_aisu_review_decimal_roundtrip_scope import analyze
class TestRoundtrip(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(float_target=6,decimal_target=4,float_roundtrip=1,decimal_roundtrip=5,canonical_bytes=1))
