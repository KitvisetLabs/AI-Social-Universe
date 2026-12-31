import json,unittest
from analyze_aisu_review_migration_edge_context_binding import P,analyze
class TestScope(unittest.TestCase):
    def test_binding(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"ordered_endpoints":6,"ordered_context":3,"ordered_review":5,"strict_chain":1})
    def test_wrong_source_held(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=d["cases"][1:4]
        r=analyze(d);self.assertEqual((r["ordered_endpoints"],r["ordered_context"],r["strict_chain"]),(3,0,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
