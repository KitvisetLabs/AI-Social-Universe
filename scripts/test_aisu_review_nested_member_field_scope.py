import json,unittest
from analyze_aisu_review_nested_member_field_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_nested(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"dict_members":6,"loose_projection":3,"exact_keys":4,"strict_all":1})
    def test_extra_and_boolean_hold(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=d["cases"][1:3]
        self.assertEqual((analyze(d)["loose_projection"],analyze(d)["strict_all"]),(2,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
