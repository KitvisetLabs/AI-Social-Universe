import json
import unittest
from analyze_timestamp_review import FIXTURE,normalize
class TestTimestamp(unittest.TestCase):
    def test_cases(self):
        for value,utc,category in json.loads(FIXTURE.read_text())["cases"]:
            with self.subTest(value=value):
                self.assertEqual(normalize(value),(utc,category))
    def test_same_instant_not_same_metadata(self):
        a=normalize("2026-01-02T05:00:00Z")
        b=normalize("2026-01-02T05:00:00+00:00")
        self.assertEqual(a[0],b[0]); self.assertNotEqual(a[1],b[1])
    def test_offset_bounds(self):
        self.assertEqual(normalize("2026-01-02T05:00:00+01:90"),(None,None))
