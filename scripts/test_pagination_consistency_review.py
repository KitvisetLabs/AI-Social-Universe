import json
import unittest
from analyze_pagination_consistency_review import FIXTURE,analyze
class TestPaginationConsistency(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]): self.assertEqual(analyze(c["before"],c["after"]),(c["expected_pages"],c["expected"]))
    def test_equal_totals_and_unique_not_complete(self):
        c=[4,3,2,1]; d=[4,3,2,0]; p,s=analyze(c,d)
        self.assertEqual(len(c),len(d)); self.assertEqual(len(set(p)),4); self.assertNotEqual(set(p),set(c)); self.assertEqual(s,"unique_but_baseline_changed")
