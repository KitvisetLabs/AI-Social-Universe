import unittest
from analyze_aisu_review_multi_boundary_manifest import analyze,load

class TestBoundary(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True,True))
        self.assertEqual(a["co_swapped_edges"],(True,True,True,False))
        self.assertEqual(a["co_duplicate_edge"],(True,True,False,False))
        self.assertEqual(a["co_skipped_edge"],(True,True,False,False))
        self.assertEqual(a["co_duplicate_segment"],(True,False,False,False))
        self.assertEqual(a["witness_wrong"],(False,False,False,False))
        self.assertEqual(sum(v[3] for v in a.values()),1)
