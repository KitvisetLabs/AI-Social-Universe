import unittest
from analyze_aisu_review_unicode_sign_scope import analyze
class TestUnicodeSign(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(raw_pair=5,normalized_pair=3,parser_pair=1,canonical_pair=1))
