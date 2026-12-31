import json,unittest
from analyze_aisu_review_policy_version_unknown_fields import P,analyze
class TestScope(unittest.TestCase):
    def test_version_scope(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"loose_projection":5,"exact_key_set":5,"exact_version_integer":3,"strict_all":1})
    def test_unknown_field_and_default_hold(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][1],d["cases"][5]]
        r=analyze(d);self.assertEqual((r["loose_projection"],r["strict_all"]),(2,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
