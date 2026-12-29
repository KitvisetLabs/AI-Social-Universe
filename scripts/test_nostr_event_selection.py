import json,unittest
from pathlib import Path
from analyze_nostr_event_selection import analyze,choose
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class SelectionTest(unittest.TestCase):
    def setUp(self):self.f=json.loads((BASE/'nostr_event_selection_fixture.json').read_text())
    def test_selection(self):
        r=analyze(self.f)
        self.assertEqual((r['observations'],len(r['result']['retained_ids']),r['authenticated_events']),(13,6,0))
    def test_tie(self):
        rows=self.f['events'][1:3]
        self.assertEqual(choose(rows)['retained_ids'],[rows[0]['id']])
    def test_order(self):
        self.assertEqual(choose(self.f['events']),choose(list(reversed(self.f['events']))))
    def test_d_key(self):
        r=choose(self.f['events'][4:7])
        self.assertEqual(len(r['retained_ids']),2)
    def test_unsupported(self):
        e={**self.f['events'][0],'kind':65535}
        with self.assertRaisesRegex(ValueError,'unsupported'):choose([e])
    def test_ephemeral(self):
        e=self.f['events'][9]
        self.assertEqual(choose([e])['retained_ids'],[])
