import json,unittest
from pathlib import Path
from analyze_aisu_review_segment_label_digest_binding import P,analyze
class TestScope(unittest.TestCase):
    def test_labels(self):
        d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
        self.assertEqual(analyze(d,pins,raw),{"content_digest_set":5,"actual_label_digest_map":4,"self_claim_match":6,"ordered_label_ranges":3,"strict_segments":1})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
