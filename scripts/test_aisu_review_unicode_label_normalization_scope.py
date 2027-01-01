import unittest
from analyze_aisu_review_unicode_label_normalization_scope import analyze
class TestLabelNormalization(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(raw_pair=5,nfc_target_pair=3,nfkc_target_pair=4,canonical_pair=1))
