import json,unittest
from analyze_aisu_review_independent_mixed_normalization_policy import P,analyze
class TestScope(unittest.TestCase):
    def test_independent_policy(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"self_policy_match":5,"independent_payload_match":3,"exact_policy_match":3,"strict_combined":2})
    def test_self_declaration_not_enough(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=d["cases"][2:5]
        r=analyze(d);self.assertEqual((r["self_policy_match"],r["strict_combined"]),(3,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
