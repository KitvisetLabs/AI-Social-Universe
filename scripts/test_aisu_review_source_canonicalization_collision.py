import json,unittest
from analyze_aisu_review_source_canonicalization_collision import P,analyze
class TestScope(unittest.TestCase):
    def test_source_alias(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"canonical_pair_set":6,"unique_raw_pair":7,"unique_canonical_pair":5,"raw_source_set":4,"strict_ordered":1})
    def test_source_collision_held(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][2]]
        r=analyze(d);self.assertEqual((r["unique_raw_pair"],r["unique_canonical_pair"],r["strict_ordered"]),(1,0,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
