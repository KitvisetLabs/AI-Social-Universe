import json,unittest
from analyze_aisu_review_nested_duplicate_label_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_duplicate_labels(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"last_wins_match":4,"normalized_last_wins_match":5,"unique_raw":4,"strict_ordered":1})
    def test_identical_duplicate_hold(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][4]]
        r=analyze(d);self.assertEqual((r["last_wins_match"],r["strict_ordered"]),(1,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
