import unittest
from analyze_aisu_review_directional_context_scope import analyze,load

class TestRoles(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True,True))
        self.assertEqual(a["co_swap_roles"],(True,True,True,False))
        self.assertEqual(a["co_stale_destination"],(True,True,True,False))
        self.assertEqual(a["co_reused_role"],(True,True,False,False))
        self.assertEqual(a["co_reverse_edge"],(True,False,False,False))
        self.assertEqual(a["wrong_witness"],(False,False,False,False))
        self.assertEqual(sum(v[3] for v in a.values()),1)
