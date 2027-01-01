import json,unittest
from pathlib import Path
from analyze_aisu_review_namespace_digest_algorithm_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_algorithm(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes();self.assertEqual(analyze(d,raw),d["expected_counts"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_authority","actual_compatibility","actual_migration"):self.assertIsNone(d[k])
