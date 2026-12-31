import json,unittest
from pathlib import Path
from analyze_aisu_review_witness_manifest_exact_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_manifest(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["expected_manifest"]["path"]).read_bytes()
        self.assertEqual(analyze(d,raw),{"path_match":5,"revision_match":5,"claimed_blob_match":6,"actual_source_blob_match":7,"strict_manifest":1})
        self.assertEqual(analyze(d,raw+b"\n")["strict_manifest"],0)
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
