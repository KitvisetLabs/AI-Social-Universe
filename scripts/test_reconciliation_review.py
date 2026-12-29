import json,unittest
from pathlib import Path
from analyze_reconciliation_review import analyze,reconcile
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class ReconcileTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'reconciliation_review_fixture.json').read_text())
    def test_totals(self):
        r=analyze(self.d)
        self.assertEqual(r['host_totals'],{'fake-a':80,'fake-b':50})
        self.assertEqual(r['duplicates'],1)
        self.assertEqual(r['actual_transactions'],0)
    def test_conflict(self):
        self.d['scenario']['records'][1]['amount']=101
        with self.assertRaisesRegex(ValueError,'conflicting duplicate'):analyze(self.d)
    def test_excess_reversal(self):
        self.d['scenario']['records'][3]['amount']=101
        with self.assertRaisesRegex(ValueError,'reversal exceeds'):analyze(self.d)
    def test_units(self):
        self.d['scenario']['records'][1]['unit']='USD'
        with self.assertRaisesRegex(ValueError,'invalid'):analyze(self.d)
    def test_fraction(self):
        self.d['scenario']['records'][0]['amount']=100.5
        with self.assertRaisesRegex(ValueError,'invalid'):analyze(self.d)
