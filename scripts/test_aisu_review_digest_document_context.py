import json,unittest
from pathlib import Path
from analyze_aisu_review_digest_document_context import P,analyze
class TestScope(unittest.TestCase):
    def test_independent_context(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes()
        self.assertEqual(analyze(d,raw),{"digest":5,"document":4,"revision":4,"purpose":5,"all":1})
    def test_wrong_document_even_with_exact_blob(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes()
        d["cases"]=[d["cases"][1]]
        r=analyze(d,raw)
        self.assertEqual((r["digest"],r["all"]),(1,0))
    def test_no_actual_authority(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_authority","actual_permission","actual_deployment"):self.assertIsNone(d[k])
