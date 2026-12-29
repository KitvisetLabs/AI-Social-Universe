import json
import unittest
from pathlib import Path
from analyze_wordpress_host_shape import analyze
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class HostShapeTest(unittest.TestCase):
    def setUp(self):
        self.f=json.loads((BASE/'wordpress_host_shape_fixture.json').read_text())
    def test_totals(self):
        r=analyze(self.f)
        self.assertEqual(r['counts']['unique_public_shape_keys'],2)
        self.assertEqual(r['counts']['hold'],9)
        self.assertEqual((r['exported_events'],r['verified_signatures'],r['live_hosts']),(0,0,0))
    def test_missing_protection(self):
        self.f['cases'][0]['post']['content']={}
        with self.assertRaisesRegex(ValueError,'classification'):
            analyze(self.f)
    def test_duplicate_not_global_id(self):
        self.f['cases'][1]['host']='fixture-a'
        with self.assertRaisesRegex(ValueError,'totals'):
            analyze(self.f)
    def test_secret_protected(self):
        self.f['cases'][0]['post']['content']['protected']=True
        with self.assertRaisesRegex(ValueError,'classification'):
            analyze(self.f)
    def test_nonfixture_host(self):
        self.f['cases'][0]['host']='unknown'
        with self.assertRaisesRegex(ValueError,'classification'):
            analyze(self.f)
