import json,unittest
from pathlib import Path
from analyze_provenance_review import review
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class ProvenanceTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'provenance_review_fixture.json').read_text())
    def test_graph(self):
        r=review(self.d)
        self.assertEqual((r['entities'],r['derivation_edges'],r['published']),(7,6,0))
    def test_cycle(self):
        self.d['objects'][0]['derived_from']=['MODEL']
        with self.assertRaisesRegex(ValueError,'cycle'):review(self.d)
    def test_missing(self):
        self.d['objects'][0]['derived_from']=['missing']
        with self.assertRaisesRegex(ValueError,'unknown source'):review(self.d)
    def test_not_training(self):
        self.d['objects'][1]['training_consent']='granted'
        with self.assertRaisesRegex(ValueError,'consent'):review(self.d)
    def test_no_upgrade(self):
        self.d['objects'][3]['claimed_reproduced']=True
        with self.assertRaisesRegex(ValueError,'evidence upgrade'):review(self.d)
    def test_translation(self):
        self.d['objects'][2]['lang']='th'
        with self.assertRaisesRegex(ValueError,'translation'):review(self.d)
