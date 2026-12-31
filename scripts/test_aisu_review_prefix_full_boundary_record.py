import unittest
from analyze_aisu_review_prefix_full_boundary_record import analyze,load

class TestBoundary(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True))
        self.assertEqual(a["co_wrong_boundary"],(True,True,False))
        self.assertEqual(a["co_absent_boundary"],(True,True,False))
        self.assertEqual(a["co_overlap"],(True,False,False))
        self.assertEqual(a["wrong_witness"],(False,False,False))
        self.assertEqual(a["missing"],(False,False,False))
        self.assertEqual(sum(v[2] for v in a.values()),1)
