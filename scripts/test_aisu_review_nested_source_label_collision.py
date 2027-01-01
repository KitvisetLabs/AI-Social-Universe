import json,unittest
from analyze_aisu_review_nested_source_label_collision import P,analyze
class TestScope(unittest.TestCase):
    def test_source_scope(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"normalized_label_projection":7,"unique_normalized_label":5,"unique_normalized_source_label":6,"strict_ordered":1})
    def test_source_collision(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=d["cases"][3:5]
        r=analyze(d);self.assertEqual((r["unique_normalized_source_label"],r["strict_ordered"]),(1,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
