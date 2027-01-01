import unittest
from analyze_aisu_review_numeric_unit_scope import analyze

class TestSyntheticScope(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(), dict(pair=5, loose_zero=6, exact_type=4, exact_unit=3, accepted=1))
