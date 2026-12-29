import json
import unittest
from analyze_research_relation_review import FIXTURE,classify
class TestResearchRelation(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(x is None for x in d["actual"].values()))
        for a,r,b,e in d["cases"]:
            with self.subTest(a=a,r=r,b=b): self.assertEqual(classify(d["nodes"],a,r,b),e)
    def test_missing_node(self): self.assertEqual(classify({},"missing","HasVersion","other"),"hold")
