import unittest
from analyze_aisu_review_serialization_policy_raw_duplicate import load,run
class TestEvidence(unittest.TestCase):
    def test_exact(self):
        f=load(); self.assertEqual(run(f),f['expected'])
    def test_null(self):
        f=load(); self.assertIsNone(f['actual_authority'])
