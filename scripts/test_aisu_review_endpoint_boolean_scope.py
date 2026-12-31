import unittest
from analyze_aisu_review_endpoint_boolean_scope import analyze
class TestTypedFlags(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(loose_pair=6,truthiness_policy=5,equality_policy=4,strict_flags=1,accepted=1))
