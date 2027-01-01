import unittest
from analyze_aisu_review_source_tuple_frame_version_length import load,run
class TestEvidence(unittest.TestCase):
    def test_exact(self):
        f=load(); self.assertEqual(run(f),f['expected'])
    def test_null(self):
        f=load(); self.assertIsNone(f['actual_authority'])
