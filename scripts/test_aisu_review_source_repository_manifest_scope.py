import json,unittest
from pathlib import Path
from analyze_aisu_review_source_repository_manifest_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_source_tuple(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["expected_manifest"]["path"]).read_bytes()
        self.assertEqual(analyze(d,raw),{"loose_alias_match":6,"repo_exact":6,"path_exact":6,"revision_exact":6,"blob_claim_exact":7,"source_blob_match":8,"strict_tuple":1})
        self.assertEqual(analyze(d,raw+b"\n")["strict_tuple"],0)
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
