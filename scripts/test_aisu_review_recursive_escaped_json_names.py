import json,unittest
from analyze_aisu_review_recursive_escaped_json_names import P,analyze
class TestScope(unittest.TestCase):
    def test_recursive_names(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"default_match":5,"raw_global_lexical_unique":4,"recursive_decoded_unique":3,"exact_raw":1})
    def test_escaped_duplicate_and_scoped_names(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        d["cases"]=[d["cases"][1],d["cases"][3]]
        self.assertEqual((analyze(d)["raw_global_lexical_unique"],analyze(d)["recursive_decoded_unique"]),(2,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
