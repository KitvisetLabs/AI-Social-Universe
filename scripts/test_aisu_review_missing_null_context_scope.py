import json,unittest
from analyze_aisu_review_missing_null_context_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_exact_presence(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"loose_defaults":4,"exact_keys":3,"explicit_null":4,"exact_document":4,"strict_all":1})
    def test_missing_not_null(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][1]]
        r=analyze(d)
        self.assertEqual((r["loose_defaults"],r["explicit_null"],r["strict_all"]),(1,0,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
