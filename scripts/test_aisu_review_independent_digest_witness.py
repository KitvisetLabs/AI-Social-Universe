import json,unittest
from pathlib import Path
from analyze_aisu_review_independent_digest_witness import P,analyze
class TestScope(unittest.TestCase):
    def setUp(self):
        self.d=json.loads(P.read_text(encoding="utf-8"))
        self.raw=(Path(__file__).resolve().parents[1]/self.d["source_path"]).read_bytes()
    def test_independent_digest(self):
        self.assertEqual(analyze(self.d,self.raw),{"self_claim_match":5,"declared_pin_match":2,"actual_pin_match":1,"combined_gate":1})
    def test_altered_baseline_rejected(self):
        with self.assertRaises(AssertionError):analyze(self.d,self.raw+b"\n")
    def test_no_authority(self):
        for k in ("real_authority","actual_permission","actual_deployment"):self.assertIsNone(self.d[k])
