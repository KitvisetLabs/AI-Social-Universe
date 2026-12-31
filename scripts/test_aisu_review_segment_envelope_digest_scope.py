import json,unittest
from pathlib import Path
from analyze_aisu_review_segment_envelope_digest_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_envelope(self):
        d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
        self.assertEqual(analyze(d,pins,raw),{"self_envelope_claim":6,"content_digest_set":5,"declared_pin_match":2,"actual_envelope_pin_match":1,"strict":1})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
