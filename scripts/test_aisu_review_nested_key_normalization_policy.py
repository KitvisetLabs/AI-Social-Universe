import json,unittest
from analyze_aisu_review_nested_key_normalization_policy import P,analyze
class TestScope(unittest.TestCase):
    def test_policies(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"decoded_unique":5,"nfc_unique":4,"nfkc_unique":3,"nfkc_casefold_unique":1,"exact_raw":1})
    def test_case_sensitive_not_folded(self):
        d=json.loads(P.read_text(encoding="utf-8"));d["cases"]=[d["cases"][0]]
        r=analyze(d);self.assertEqual((r["decoded_unique"],r["nfkc_casefold_unique"]),(1,0))
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_identity","actual_authority","actual_deployment"):self.assertIsNone(d[k])
