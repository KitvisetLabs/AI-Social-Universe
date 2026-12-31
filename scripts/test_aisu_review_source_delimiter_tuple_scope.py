import json,unittest
from analyze_aisu_review_source_delimiter_tuple_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_delimiter(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"joined_set":5,"tuple_set":3,"unique_join":4,"unique_tuple":5,"strict_ordered":1})
    def test_collision(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][2]]
        r=analyze(d);self.assertEqual((r["unique_join"],r["unique_tuple"],r["strict_ordered"]),(0,1,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
