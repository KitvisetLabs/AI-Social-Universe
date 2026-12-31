import unittest
from analyze_aisu_review_signed_token_declared_type_scope import analyze
class TestTokenType(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(pair=4,token_pair=5,declared_int_pair=4,parsed_int_pair=4,signed_pair=5,canonical_token_pair=3,accepted=1))
