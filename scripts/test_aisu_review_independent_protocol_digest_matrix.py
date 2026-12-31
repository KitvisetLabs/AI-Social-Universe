import json,unittest
from analyze_aisu_review_independent_protocol_digest_matrix import P,analyze
class TestScope(unittest.TestCase):
    def test_matrix(self):
        d=json.loads(P.read_text(encoding="utf-8"));self.assertEqual(analyze(d),d["expected_counts"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_authority","actual_compatibility","actual_migration"):self.assertIsNone(d[k])
