import json,unittest
from analyze_aisu_review_projection_witness_preservation import P,analyze
class TestScope(unittest.TestCase):
    def test_independent_witness(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"normalized_projection":5,"raw_ordered_witness":1,"exact_key_set":4,"exact_gate":1})
    def test_reordered_witness_does_not_authenticate(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        d["cases"]=[d["cases"][1]]
        self.assertEqual(analyze(d)["normalized_projection"],1)
        self.assertEqual(analyze(d)["exact_gate"],0)
    def test_null_actual(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_permission","actual_deployment"):self.assertIsNone(d[k])
