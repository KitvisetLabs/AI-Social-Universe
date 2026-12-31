import unittest
from analyze_aisu_review_token_schema_preparse_scope import analyze
class TestPreparse(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(pair=5,token_string_pair=3,declared_int_pair=5,schema_pair=2,parsed_int_pair=1,accepted=1))
