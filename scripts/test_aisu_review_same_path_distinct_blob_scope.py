import json,unittest
from pathlib import Path
from analyze_aisu_review_same_path_distinct_blob_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_exact_prefixes(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["path"]).read_bytes()
        self.assertEqual(analyze(d,raw),d["expected"])
        self.assertFalse(analyze(d,b"X"+raw[1:])["new_blob_exact"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
