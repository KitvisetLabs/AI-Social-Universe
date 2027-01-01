import unittest
from analyze_aisu_review_source_document_presence_scope import analyze,load

class TestPresence(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True))
        self.assertEqual(a["missing_source"],(True,False,False))
        self.assertEqual(a["missing_destination"],(True,False,False))
        self.assertEqual(a["stale_source"],(True,True,False))
        self.assertEqual(a["stale_destination"],(True,True,False))
        self.assertEqual(a["wrong_witness"],(False,True,False))
        self.assertEqual(sum(v[2] for v in a.values()),1)
