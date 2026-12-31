import json,unittest
from pathlib import Path
from analyze_aisu_review_same_blob_revision_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_same_blob(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["expected"]["path"]).read_bytes()
        self.assertEqual(analyze(d,raw),{"claimed_blob":4,"observed_tuple":2,"expected_revision":4,"strict_envelope":1})
        self.assertEqual([o["blob"] for o in d["observations"]],[d["expected"]["blob"]]*2)
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
