import json,unittest
from pathlib import Path
from analyze_aisu_review_workflow_prefix_mutation_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_mutation(self):
        d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
        self.assertEqual(analyze(d,pins,raw),{"old_prefix_exact":5,"append_segment_exact":2,"full_length_exact":4,"full_blob_exact":1,"strict":1})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
