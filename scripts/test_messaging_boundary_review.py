import json
import unittest
from analyze_messaging_boundary_review import FIXTURE,classify
class TestMessagingBoundary(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text())
        self.assertTrue(all(v is None for v in d["actual"].values()))
        for id,change,expected in d["cases"]:
            with self.subTest(id=id):
                self.assertEqual(classify(d["base"]|change),expected)
    def test_missing(self):
        self.assertEqual(classify({}),"hold")
    def test_not_auth(self):
        d=json.loads(FIXTURE.read_text())
        self.assertEqual(classify(d["base"]),"shape_marked_not_secure")
