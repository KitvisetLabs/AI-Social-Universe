import json,unittest
from analyze_aisu_review_annotation_empty_collection_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_empty_types(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"falsy_default":6,"present":6,"array_type":2,"explicit_empty_array":1})
    def test_nonempty_null_not_empty(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][-1]]
        self.assertEqual((analyze(d)["array_type"],analyze(d)["explicit_empty_array"]),(1,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
