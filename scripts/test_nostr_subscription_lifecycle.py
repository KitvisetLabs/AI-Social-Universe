import json,unittest
from pathlib import Path
from analyze_nostr_subscription_lifecycle import run,step
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class LifecycleTest(unittest.TestCase):
    def setUp(self):self.f=json.loads((BASE/'nostr_subscription_lifecycle.json').read_text())
    def test_trace(self):
        r=run(self.f)
        self.assertEqual((r['steps'],r['remaining'],r['network_connections'],r['authenticated_events']),(17,0,0,0))
        self.assertEqual(r['outcomes']['unknown_subscription'],3)
    def test_replace(self):
        st={('fixture-a','s'):True,('fixture-b','s'):True}
        self.assertEqual(step(st,{'c':'fixture-a','op':'REQ','sub':'s'},self.f['fixture_connections']),'replaced')
        self.assertEqual(st,{('fixture-a','s'):False,('fixture-b','s'):True})
    def test_eose_not_closed(self):
        st={('fixture-a','s'):False}
        step(st,{'c':'fixture-a','op':'EOSE','sub':'s'},self.f['fixture_connections'])
        self.assertIn(('fixture-a','s'),st)
        self.assertTrue(st[('fixture-a','s')])
    def test_disconnect(self):
        st={('fixture-a','s'):True,('fixture-b','s'):True}
        step(st,{'c':'fixture-a','op':'DISCONNECT','sub':None},self.f['fixture_connections'])
        self.assertEqual(st,{('fixture-b','s'):True})
    def test_limit(self):
        st={}
        self.assertEqual(step(st,{'c':'fixture-a','op':'REQ','sub':'x'*64},self.f['fixture_connections']),'created')
        self.assertEqual(step(st,{'c':'fixture-a','op':'REQ','sub':'x'*65},self.f['fixture_connections']),'invalid_subscription_id')
