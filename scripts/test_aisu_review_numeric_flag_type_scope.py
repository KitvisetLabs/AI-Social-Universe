import unittest
from analyze_aisu_review_numeric_flag_type_scope import analyze
class TestIndependentTypes(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(loose_pair=6,numeric_strict=2,flag_strict=3,accepted=1))
