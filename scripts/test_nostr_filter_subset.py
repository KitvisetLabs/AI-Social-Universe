import json,unittest
from pathlib import Path
from analyze_nostr_filter_subset import evaluate,matches
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class FilterTest(unittest.TestCase):
    def setUp(self):self.f=json.loads((BASE/'nostr_filter_subset.json').read_text())
    def test_results(self):
        r=evaluate(self.f)
        self.assertEqual(len(r['cases']),11)
        self.assertEqual(r['cases']['empty'],0)
        self.assertEqual(r['cases']['inclusive'],2)
        self.assertIsNone(r['cases']['unsupported_limit'])
        self.assertEqual(r['published'],0)
    def test_invalid_hex(self):
        with self.assertRaisesRegex(ValueError,'hex'):matches(self.f['events'][0],{'ids':['x']})
    def test_invalid_kind(self):
        with self.assertRaisesRegex(ValueError,'kind'):matches(self.f['events'][0],{'kinds':[True]})
    def test_first_tag_only(self):
        self.assertFalse(matches(self.f['events'][0],{'#t':['ignored']}))
    def test_time_boundary(self):
        self.assertTrue(matches(self.f['events'][0],{'since':100,'until':100}))
