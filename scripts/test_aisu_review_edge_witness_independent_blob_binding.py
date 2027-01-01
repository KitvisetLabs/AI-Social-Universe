import json,unittest
from pathlib import Path
from analyze_aisu_review_edge_witness_independent_blob_binding import P,analyze
class TestScope(unittest.TestCase):
    def test_independent_pin(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes()
        self.assertEqual(analyze(d,raw),{"self_digest_match":6,"linked_adjacency":5,"declared_independent_match":2,"actual_independent_match":1,"strict_combined":1})
        with self.assertRaises(AssertionError):analyze(d,raw+b"\n")
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_compatibility","actual_migration","actual_authority"):self.assertIsNone(d[k])
