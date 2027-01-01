import unittest
from analyze_aisu_review_numeric_endpoint_semantics import analyze
class TestEndpoints(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(pair=5,own=5,independent_member=5,exact_declared=2,unit=5,accepted=1))
