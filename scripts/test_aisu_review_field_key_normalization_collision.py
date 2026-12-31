import unittest, json
from analyze_aisu_review_field_key_normalization_collision import analyze,P
class TestScope(unittest.TestCase):
    def test_independent_counts(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        result,collisions=analyze(d)
        self.assertEqual(result,{"raw_collision":1,"nfc_collision":2,"nfkc_collision":4,"nfkc_set_match":5,"strict_gate":1})
        self.assertEqual(collisions,["compat-collision","compat-collision-reversed","raw-duplicate","canonical-accent-collision"])
    def test_no_actual_claims(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_permission","actual_deployment"):
            self.assertIsNone(d[k])
    def test_reverse_order_does_not_rescue_collision(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for c in d["cases"]:
            c["pairs"].reverse()
        self.assertEqual(analyze(d)[0]["strict_gate"],1)
