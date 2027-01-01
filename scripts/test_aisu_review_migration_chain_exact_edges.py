import json,unittest
from analyze_aisu_review_migration_chain_exact_edges import P,analyze
class TestScope(unittest.TestCase):
    def test_chain(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"loose_reachable":7,"strict_endpoint_order":2,"typed_edge_set_match":3,"strict_chain":1})
    def test_skip_is_not_exact(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][1]]
        r=analyze(d);self.assertEqual((r["loose_reachable"],r["strict_chain"]),(1,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
