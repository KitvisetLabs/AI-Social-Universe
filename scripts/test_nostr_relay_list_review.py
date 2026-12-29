import unittest
from analyze_nostr_relay_list_review import load,evaluate,split_roles
class TestRelayMetadata(unittest.TestCase):
    def test_fixture(self):
        d=load()
        self.assertEqual(evaluate(d),d['expected'])
    def test_order_idempotence(self):
        d=load()
        d['lists']['author']=d['lists']['author'][::-1]+[d['lists']['author'][0]]
        self.assertEqual(evaluate(d),d['expected'])
    def test_not_live(self):
        for tags in ([['r','wss://example.org']], [['r','wss://a.invalid','both']], [['r','wss://a.invalid','unknown']]):
            with self.assertRaises(ValueError): split_roles(tags)
    def test_marker_absence(self):
        self.assertEqual(split_roles([['r','wss://a.invalid']]),({'wss://a.invalid'},{'wss://a.invalid'}))
