import unittest
from analyze_aisu_review_key_value_normalization_scope import analyze
class TestKeyValueScope(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(raw_pair=5,exact_key_pair=3,nfc_value_pair=5,nfkc_both_pair=6,key_and_nfc_value=2,canonical_pair=1))
