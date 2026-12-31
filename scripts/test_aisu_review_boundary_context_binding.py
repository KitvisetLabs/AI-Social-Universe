import unittest
from analyze_aisu_review_boundary_context_binding import analyze,load

class TestContext(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True,True))
        self.assertEqual(a["co_swap_context"],(True,True,True,False))
        self.assertEqual(a["co_reuse_context"],(True,True,False,False))
        self.assertEqual(a["co_missing_context"],(True,True,False,False))
        self.assertEqual(a["co_wrong_edges"],(True,False,False,False))
        self.assertEqual(a["witness_wrong"],(False,False,False,False))
        self.assertEqual(sum(v[3] for v in a.values()),1)
