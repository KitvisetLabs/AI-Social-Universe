import json,unittest
from analyze_aisu_review_hash_declaration_schema_exact import P,analyze
class TestScope(unittest.TestCase):
    def test_decl(self):
        d=json.loads(P.read_text(encoding="utf-8"));self.assertEqual(analyze(d),d["expected_counts"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_authority","actual_compatibility","actual_migration"):self.assertIsNone(d[k])
