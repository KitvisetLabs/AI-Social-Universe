import unittest
from analyze_nostr_list_namespace_review import evaluate,list_key,intent_mark
class TestNamespace(unittest.TestCase):
    def test_fixture(self):
        for name,got,expected in evaluate():
            with self.subTest(name=name): self.assertEqual(got,expected)
    def test_same_title_not_same_set(self):
        self.assertNotEqual(list_key('owner-a',30000,'a','x'),list_key('owner-a',30000,'b','x'))
        self.assertEqual(list_key('owner-a',30000,'a','x'),list_key('owner-a',30000,'a','y'))
    def test_private_never_marked_public(self):
        self.assertEqual(intent_mark('private','public-tags'),'hold')
        self.assertEqual(intent_mark('private','opaque-content-marker'),'held-private')
