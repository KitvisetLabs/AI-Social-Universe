import json,unittest
from pathlib import Path
from analyze_aisu_review_independent_range_partition_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_ranges(self):
        d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
        self.assertEqual(analyze(d,pins,raw),{"summed_length_match":4,"full_union":5,"disjoint_complete":3,"exact_ordered_partition":1})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
