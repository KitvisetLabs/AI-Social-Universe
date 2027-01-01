import unittest
from analyze_aisu_review_translation_route_uniqueness import analyze,load

class TestRoutes(unittest.TestCase):
    def test_cases(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True,True))
        self.assertEqual(a["duplicate"],(True,True,False,False))
        self.assertEqual(a["collision"],(True,True,False,False))
        self.assertEqual(a["wrong_mapping"],(True,True,True,False))
        self.assertEqual(a["reordered"],(False,True,True,True))
        self.assertEqual(a["missing"],(False,False,False,False))
        self.assertEqual(sum(v[3] for v in a.values()),2)
