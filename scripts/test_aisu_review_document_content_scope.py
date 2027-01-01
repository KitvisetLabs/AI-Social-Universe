import unittest
from analyze_aisu_review_document_content_scope import analyze,load

class TestDocument(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True))
        self.assertEqual(a["co_altered_body"],(True,True,False))
        self.assertEqual(a["co_stale_version"],(True,True,False))
        self.assertEqual(a["co_wrong_name"],(True,False,False))
        self.assertEqual(a["wrong_witness"],(False,False,False))
        self.assertEqual(a["missing"],(False,False,False))
        self.assertEqual(sum(v[2] for v in a.values()),1)
