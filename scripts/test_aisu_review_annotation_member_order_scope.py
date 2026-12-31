import json,unittest
from analyze_aisu_review_annotation_member_order_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_members(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"list":7,"string_members":4,"loose_sorted_text":3,"exact_order":1})
    def test_reordered_and_number_hold(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=d["cases"][1:3]
        self.assertEqual((analyze(d)["loose_sorted_text"],analyze(d)["exact_order"]),(2,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
