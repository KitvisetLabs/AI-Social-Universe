import json,unittest
from analyze_aisu_review_policy_declaration_schema_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_schema(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"last_wins_match":4,"nfkc_last_wins_match":6,"unique_exact_keys":5,"strict_declared_map":2,"strict_raw_order":1})
    def test_duplicates_hold(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=d["cases"][1:3]
        r=analyze(d);self.assertEqual((r["last_wins_match"],r["strict_declared_map"]),(2,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
