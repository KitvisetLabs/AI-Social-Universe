import unittest
from analyze_aisu_review_decimal_parser_scope import analyze
class TestDecimalScope(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(raw_pair=5,float_member=4,decimal_member=5,strict_int=1,accepted=1))
