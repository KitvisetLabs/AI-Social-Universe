import json,unittest
from analyze_aisu_review_policy_migration_metadata import P,analyze
class TestScope(unittest.TestCase):
    def test_metadata(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"loose_increment":6,"exact_endpoints":4,"review_ref_match":6,"strict_metadata":1})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
