import unittest
from analyze_aisu_review_prefix_completion_scope import analyze,load

class TestScope(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["full"],(True,True,True))
        self.assertEqual(a["prefix_expected"],(True,True,True))
        self.assertEqual(a["co_truncated"],(True,False,False))
        self.assertEqual(a["co_relabel"],(True,True,False))
        self.assertEqual(a["overlong"],(True,False,False))
        self.assertEqual(a["missing"],(False,False,False))
        self.assertEqual(sum(v[0] for v in a.values()),5)
        self.assertEqual(sum(v[1] for v in a.values()),3)
        self.assertEqual(sum(v[2] for v in a.values()),2)
