import json,unittest
from analyze_aisu_review_migration_adjacent_witness_pins import P,analyze
class TestScope(unittest.TestCase):
    def test_chain(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"ordered_endpoints":6,"linked_adjacent":5,"ordered_pins":2,"strict_chain":1})
    def test_self_replaced_middle_held(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][2]]
        r=analyze(d);self.assertEqual((r["linked_adjacent"],r["ordered_pins"],r["strict_chain"]),(1,0,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
