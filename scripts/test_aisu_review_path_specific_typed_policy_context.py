import unittest
from analyze_aisu_review_path_specific_typed_policy_context import load,run
class TestEvidence(unittest.TestCase):
    def test_exact(self):
        f=load(); self.assertEqual(run(f),f['expected'])
    def test_null(self):
        f=load(); self.assertIsNone(f['actual_authority'])
