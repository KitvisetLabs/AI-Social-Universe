import json
import unittest
from pathlib import Path
from analyze_abhidhamma_crosswalk import analyze,comparison
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class CrosswalkTest(unittest.TestCase):
    def setUp(self):
        self.r=json.loads((BASE/'module_registry.json').read_text())
        self.d=json.loads((BASE/'abhidhamma_research_crosswalk.json').read_text())
    def test_results(self):
        r=analyze(self.r,self.d)
        self.assertEqual(r['modules'],17)
        self.assertEqual(r['fee_cases'],{'arithmetic_matches':1,'arithmetic_mismatch':2,'incomplete':1})
        self.assertEqual(r['actual_transactions'],0)
    def test_missing(self):
        self.d['modules'].pop()
        with self.assertRaisesRegex(ValueError,'coverage'):
            analyze(self.r,self.d)
    def test_source(self):
        self.d['modules'][0]['canon_source']['license']=''
        with self.assertRaisesRegex(ValueError,'attribution'):
            analyze(self.r,self.d)
    def test_gate(self):
        self.d['modules'][0]['technical_approval']=True
        with self.assertRaisesRegex(ValueError,'gate'):
            analyze(self.r,self.d)
    def test_negative_amount(self):
        c=self.d['synthetic_comparison']['cases'][0]
        c['host_fee_cu']=-5
        with self.assertRaisesRegex(ValueError,'invalid'):
            comparison(c)
