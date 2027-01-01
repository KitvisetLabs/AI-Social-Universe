import unittest
from analyze_wp_wxr_portability_review import review,load
class TestPortability(unittest.TestCase):
    def test_fixture(self):
        d=load()
        self.assertEqual(review(d),(d['records_expected'],d['expected_status']))
    def test_same_id_different_hosts(self):
        d=load()
        records,_=review(d)
        self.assertEqual([r for r in records if r[1]==5],[['host-a',5,'attachment'],['host-b',5,'attachment']])
    def test_one_mutation(self):
        d=load()
        d['companion_fixture_bytes']['host-a']['5']='jello'
        self.assertEqual(review(d)[1]['host-a:5'],'hold-hash-mismatch')
    def test_no_remote_xml(self):
        d=load()
        d['sources_xml']['host-a']='<!DOCTYPE rss>'+d['sources_xml']['host-a']
        with self.assertRaises(ValueError): review(d)
