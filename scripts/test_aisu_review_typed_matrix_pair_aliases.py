import json,unittest
from analyze_aisu_review_typed_matrix_pair_aliases import P,analyze
class TestScope(unittest.TestCase):
    def test_typed_pairs(self):
        d=json.loads(P.read_text(encoding="utf-8"));self.assertEqual(analyze(d),d["expected_counts"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_authority","actual_compatibility","actual_migration"):self.assertIsNone(d[k])
