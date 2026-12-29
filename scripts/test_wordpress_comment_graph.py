import json,unittest
from pathlib import Path
from analyze_wordpress_comment_graph import report
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class CommentGraphTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'wordpress_comment_graph_fixture.json').read_text())
    def test_results(self):
        r=report(self.d)
        self.assertEqual(r['counts'],{'shape_consistent':4,'hold':8})
        self.assertEqual(r['exported_comments'],0)
    def test_duplicate(self):
        self.d['comments'].append(self.d['comments'][0])
        with self.assertRaisesRegex(ValueError,'duplicate'):report(self.d)
    def test_cross_host_parent(self):
        self.d['comments'][3]['expect']='shape_consistent'
        with self.assertRaisesRegex(ValueError,'shape mismatch'):report(self.d)
    def test_held_ancestor(self):
        self.d['comments'][0]['status']='hold'
        with self.assertRaisesRegex(ValueError,'shape mismatch'):report(self.d)
    def test_parent_cycle(self):
        self.d['comments'][0]['parent']=2
        with self.assertRaisesRegex(ValueError,'shape mismatch'):report(self.d)
    def test_missing_post_protection(self):
        del self.d['posts'][0]['protected']
        with self.assertRaisesRegex(ValueError,'shape mismatch'):report(self.d)
