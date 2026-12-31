import unittest
from analyze_aisu_review_scope_translation_manifest import analyze,load

class TestTranslation(unittest.TestCase):
    def test_negative_controls(self):
        a=analyze(load())
        self.assertEqual(sum(v[0] for v in a.values()),3)
        self.assertEqual(sum(v[1] for v in a.values()),1)
        self.assertEqual(a["co_swap"],(True,False))
        self.assertEqual(a["co_stale"],(True,False))
        self.assertEqual(a["both_missing"],(False,False))
        self.assertEqual(a["witness_missing"],(False,False))
        self.assertEqual(a["witness_wrong"],(False,False))
        self.assertEqual(a["exact"],(True,True))
    def test_reference_relabel_fails(self):
        d=load()
        d["expected"]["new_label"]="new-gamma"
        with self.assertRaises(AssertionError):
            analyze(d)
