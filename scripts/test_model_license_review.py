import json
import unittest
from analyze_model_license_review import FIXTURE,classify,family_uniform
class TestModelLicense(unittest.TestCase):
    def test_public_records(self):
        d=json.loads(FIXTURE.read_text())
        self.assertTrue(all(v is None for v in d["actual"].values()))
        self.assertFalse(family_uniform(d["records"]))
        self.assertEqual([classify(r) for r in d["records"]],["label_concordance_not_use_approval","hold_license_page_unavailable","label_concordance_not_use_approval"])
    def test_conflicts(self):
        self.assertEqual(classify({"declared":"apache-2.0","publisher":"qwen","license_page_accessed":True}),"hold_missing_or_conflicting_label")
        self.assertEqual(classify({}),"hold_missing_or_conflicting_label")
    def test_uniform_is_not_approval(self):
        r={"declared":"apache-2.0","publisher":"apache-2.0","license_page_accessed":True}
        self.assertTrue(family_uniform([r,r]))
        self.assertEqual(classify(r),"label_concordance_not_use_approval")
