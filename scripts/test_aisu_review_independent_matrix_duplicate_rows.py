import json,unittest
from analyze_aisu_review_independent_matrix_duplicate_rows import P,analyze
class TestScope(unittest.TestCase):
    def test_duplicates(self):
        d=json.loads(P.read_text(encoding="utf-8"));self.assertEqual(analyze(d),d["expected_counts"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_authority","actual_compatibility","actual_migration"):self.assertIsNone(d[k])
