import json,unittest
from analyze_aisu_review_context_type_alias_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_exact_types(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"loose_all":6,"strict_document":4,"strict_revision":4,"strict_purpose":5,"strict_all":1})
    def test_bool_not_int(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][3]]
        self.assertEqual((analyze(d)["loose_all"],analyze(d)["strict_all"]),(1,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_authority","actual_permission","actual_deployment"):self.assertIsNone(d[k])
