import unittest
from analyze_aisu_review_token_whitespace_scope import analyze
class TestWhitespace(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(raw_pair=5,strip_canonical_pair=5,parser_int_pair=4,canonical_pair=1))
