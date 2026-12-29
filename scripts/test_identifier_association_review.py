import json
import unittest
from analyze_identifier_association_review import FIXTURE,annotate
class TestIdentifier(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text())
        self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(annotate(d["followed_key"],c),{"marker":c["expected"],"existing_follow_key":d["followed_key"]})
    def test_changed_map_never_changes_follow(self):
        d=json.loads(FIXTURE.read_text())
        c=next(c for c in d["cases"] if c["id"]=="different-profile")
        self.assertNotEqual(c["profile_key"],d["followed_key"])
        self.assertEqual(annotate(d["followed_key"],c)["existing_follow_key"],d["followed_key"])
