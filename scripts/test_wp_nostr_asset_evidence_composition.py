import unittest
from analyze_wp_nostr_asset_evidence_composition import evaluate,classify,load_wxr
class TestComposition(unittest.TestCase):
    def test_fixture(self):
        for name,got,expected in evaluate():
            with self.subTest(name=name): self.assertEqual(got,expected)
    def test_rights_do_not_create_bytes(self):
        self.assertEqual(classify(load_wxr(),'host-b',5,True,True),'hold-source-bytes')
    def test_bytes_do_not_grant_rights(self):
        self.assertEqual(classify(load_wxr(),'host-a',5,None,True),'hold-rights-or-consent')
    def test_mutated_byte(self):
        d=load_wxr()
        d['companion_fixture_bytes']['host-a']['5']='jello'
        self.assertEqual(classify(d,'host-a',5,True,True),'hold-source-bytes')
