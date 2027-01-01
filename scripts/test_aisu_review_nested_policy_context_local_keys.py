import unittest
from analyze_aisu_review_nested_policy_context_local_keys import load,run
class TestEvidence(unittest.TestCase):
    def test_exact(self):
        f=load(); self.assertEqual(run(f),f['expected'])
    def test_null(self):
        f=load(); self.assertIsNone(f['actual_authority'])
