import json,unittest
from analyze_aisu_review_json_tuple_byte_frame_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_frame(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"byte_length_matches":6,"parsed_tuple_matches":4,"nfkc_tuple_matches":6,"raw_matches":2,"strict_frame":1})
    def test_codepoints_not_bytes(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][5]]
        self.assertEqual((analyze(d)["raw_matches"],analyze(d)["strict_frame"]),(1,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
