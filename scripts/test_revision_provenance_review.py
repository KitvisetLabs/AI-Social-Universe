import json
import unittest
from analyze_revision_provenance_review import FIXTURE,key
class TestRevisionProvenance(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]): self.assertEqual(key(c),c["expected"])
    def test_crosshost_and_truthy(self):
        d=json.loads(FIXTURE.read_text()); a,b=d["cases"][:2]; self.assertEqual(a["revision"],b["revision"]); self.assertNotEqual(key(a),key(b)); self.assertIsNone(key(a|{"edit_parent_marked":1}))
