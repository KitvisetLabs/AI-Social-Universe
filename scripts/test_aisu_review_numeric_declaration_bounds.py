import unittest
from analyze_aisu_review_numeric_declaration_bounds import analyze
class TestBounds(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(pair=5,own_bounds=5,pinned_bounds=2,unit=5,accepted=1))
