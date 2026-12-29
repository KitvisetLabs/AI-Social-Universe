import json, unittest
from pathlib import Path
from analyze_nostr_marked_thread import report,check
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class ThreadTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'nostr_marked_thread_fixture.json').read_text())
    def test_totals(self):
        r=report(self.d)
        self.assertEqual(r['counts'],{'shape_matches':2,'hold':6})
        self.assertEqual((r['authorized'],r['published'],r['verified_signatures']),(0,0,0))
    def test_parent(self):
        c=self.d['cases'][1]
        c['marked'].pop()
        self.assertEqual(check(c),'hold')
    def test_other_kind(self):
        c=self.d['cases'][0]
        c['post_kind']=42
        self.assertEqual(check(c),'hold')
    def test_order(self):
        c=self.d['cases'][1]
        c['marked'].reverse()
        self.assertEqual(check(c),'hold')
    def test_unknown(self):
        c=self.d['cases'][1]
        c['root']=None
        self.assertEqual(check(c),'hold')
