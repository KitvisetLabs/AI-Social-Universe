import json,unittest
from pathlib import Path
from analyze_wp_nostr_mapping import evaluate
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class IntegrationTest(unittest.TestCase):
    def setUp(self):
        self.g=json.loads((BASE/'wordpress_comment_graph_fixture.json').read_text())
        self.p=json.loads((BASE/'wp_nostr_mapping_review_fixture.json').read_text())
    def test_result(self):
        self.assertEqual(evaluate(self.g,self.p),{'shape_matches':3,'held_graph':8,'held_missing_reference':1,'actual_exports':0})
    def test_collision(self):
        self.p['references'].append({**self.p['references'][0],'host':'fixture-b'})
        with self.assertRaisesRegex(ValueError,'ambiguous'):evaluate(self.g,self.p)
    def test_parent_missing(self):
        self.p['references'].pop()
        with self.assertRaisesRegex(ValueError,'integration fixture mismatch'):evaluate(self.g,self.p)
    def test_invalid_graph(self):
        self.g['comments'][0]['status']='hold'
        with self.assertRaisesRegex(ValueError,'shape mismatch'):evaluate(self.g,self.p)
    def test_other_kind(self):
        self.p['references'][0]['kind']=0
        with self.assertRaisesRegex(ValueError,'integration fixture mismatch'):evaluate(self.g,self.p)
