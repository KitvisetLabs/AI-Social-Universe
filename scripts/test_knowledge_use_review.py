import json,unittest
from pathlib import Path
from analyze_knowledge_use_review import analyze,shape
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class KnowledgeTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'knowledge_use_review_fixture.json').read_text())
    def test_results(self):
        r=analyze(self.d)
        self.assertEqual(r['counts'],{'checklist_marked_only':2,'hold':8})
        self.assertEqual((r['actual_authorizations'],r['training_jobs'],r['charged_transactions']),(0,0,0))
    def test_read_not_train(self):
        c=self.d['cases'][0];c['action']='train'
        self.assertEqual(shape(c),'hold')
    def test_unknown_budget(self):
        c=self.d['cases'][0];c['budget_known']=None
        self.assertEqual(shape(c),'hold')
    def test_boolean_string(self):
        c=self.d['cases'][0];c['read']='true'
        self.assertEqual(shape(c),'hold')
