import json,unittest
from analyze_aisu_review_json_trailing_duplicate_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_document_frame(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"prefix_match":6,"full_default_match":5,"unique_full_parse":5,"exact_raw":1})
    def test_duplicate(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][3]]
        r=analyze(d);self.assertEqual((r["full_default_match"],r["unique_full_parse"],r["exact_raw"]),(1,0,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
