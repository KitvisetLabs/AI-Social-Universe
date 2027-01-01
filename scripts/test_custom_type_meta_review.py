import json
import unittest
from analyze_custom_type_meta_review import FIXTURE,classify
class TestCustomMeta(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(v is None for v in d["actual"].values()))
        for id,change,expected in d["cases"]:
            with self.subTest(case=id): self.assertEqual(classify(d["base"]|change),expected)
    def test_missing_flags(self): self.assertEqual(classify({}),"hold")
    def test_truthy_permission(self):
        d=json.loads(FIXTURE.read_text()); self.assertEqual(classify(d["base"]|{"actual_permission_review_marked":1}),"hold")
