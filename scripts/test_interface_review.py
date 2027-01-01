import copy
import json
import unittest
from pathlib import Path
from analyze_interface_review import report
BASE = Path(__file__).resolve().parents[1]/'research/architecture'
class ReviewTest(unittest.TestCase):
    def setUp(self):
        self.reg=json.loads((BASE/'module_registry.json').read_text())
        self.fx=json.loads((BASE/'interface_review_cases.json').read_text())
    def test_counts(self):
        r=report(self.reg,self.fx)
        self.assertEqual(r['counts'],{'fixture_blocked':24,'fixture_prerequisites_marked_only':4})
        self.assertEqual(len(r['module_layers']),17)
        self.assertFalse(r['publication_allowed'])
        self.assertFalse(r['runtime_evidence'])
    def test_cycle(self):
        self.reg['modules'][0]['proposed_dependency_ids']=['M01']
        with self.assertRaisesRegex(ValueError,'cycle'):
            report(self.reg,self.fx)
    def test_missing_negative(self):
        self.fx['cases'].pop()
        with self.assertRaisesRegex(ValueError,'negative controls'):
            report(self.reg,self.fx)
    def test_forged_true_string(self):
        c=self.fx['cases'][0]
        c['assertions'][next(iter(c['assertions']))]='true'
        with self.assertRaisesRegex(ValueError,'mismatch'):
            report(self.reg,self.fx)
    def test_later_phase(self):
        self.reg['modules'][0]['proposed_dependency_ids']=['M02']
        with self.assertRaisesRegex(ValueError,'later-phase'):
            report(self.reg,self.fx)
    def test_no_publish(self):
        self.reg['contracts'][0]['publication_allowed']=True
        with self.assertRaisesRegex(ValueError,'scope'):
            report(self.reg,self.fx)
