import unittest
from analyze_nostr_asset_comment_scope_review import evaluate
class TestCommentScope(unittest.TestCase):
    def test_fixture(self):
        results=evaluate()
        for name,got,expected in results:
            with self.subTest(name=name): self.assertEqual(got,expected)
        self.assertEqual(sum(got=='marked-only' for _,got,_ in results),2)
    def test_cross_root_and_author_hold(self):
        marks={name:got for name,got,_ in evaluate()}
        self.assertEqual(marks['mixed-root-parent'],'hold')
        self.assertEqual(marks['wrong-parent-author'],'hold')
