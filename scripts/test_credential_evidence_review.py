import json
import unittest
from analyze_credential_evidence_review import FIXTURE,classify
class TestCredentialEvidence(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(v is None for v in d["actual"].values())); base=dict.fromkeys(d["markers"],True)
        for c in d["cases"]:
            with self.subTest(case=c["id"]): self.assertEqual(classify(d["markers"],base|c["changes"]),c["expected"])
    def test_missing_extra(self):
        self.assertEqual(classify(["proof"],{}),"hold"); self.assertEqual(classify(["proof"],{"proof":True,"extra":True}),"hold")
    def test_no_grant(self): self.assertEqual(classify(["proof"],{"proof":True}),"research_markers_only_not_authorization")
