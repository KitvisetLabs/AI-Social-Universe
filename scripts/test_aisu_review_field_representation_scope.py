import unittest
from analyze_aisu_review_field_representation_scope import analyze,load

class TestFields(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["exact"],(True,True,True))
        self.assertEqual(a["allowed_payload_reorder"],(True,True,True))
        self.assertEqual(a["co_label_mode_downgrade"],(True,True,False))
        self.assertEqual(a["wrong_label"],(False,True,False))
        self.assertEqual(a["payload_duplicate"],(False,False,False))
        self.assertEqual(a["missing_payload"],(False,False,False))
        self.assertEqual(sum(v[2] for v in a.values()),2)
