import json
import unittest
from analyze_language_filter_review import FIXTURE, filter_ids

class TestBasicFiltering(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text())
        for query, expected in d["cases"]:
            with self.subTest(query=query):
                self.assertEqual(filter_ids(d["records"],query),expected)
    def test_prefix_boundary_and_unknown(self):
        self.assertEqual(filter_ids([["x","tha"],["y","TH"],["z",None]],"th"),["y"])
    def test_extended_not_accepted(self):
        self.assertIsNone(filter_ids([],"zh-*-TW"))
