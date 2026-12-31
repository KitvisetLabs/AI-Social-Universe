import unittest
from analyze_aisu_review_large_integer_exact_scope import analyze
class TestLargeIntegerScope(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(raw_pair=5,binary64_equal=5,decimal_equal=3,strict_int_equal=1,accepted=1))
