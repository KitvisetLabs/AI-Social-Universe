import json,unittest
from pathlib import Path
from analyze_aisu_review_append_boundary_offset_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_boundary(self):
        d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
        self.assertEqual(analyze(d,pins,raw),{"coerced_end_match":6,"typed_values_match":3,"full_blob_match":6,"strict_boundary":1})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
