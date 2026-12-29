import json
import unittest
from analyze_relay_size_review import FIXTURE,check
class TestRelaySizes(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(check(c["content"],c.get("limits",d["limits"])),(c["expected"],c["expected_bytes"],c["expected_codepoints"]))
    def test_same_char_count_not_bytes(self):
        caps={"max_message_length":32,"max_content_length":5}
        a,b=check("abcde",caps),check("กขคงจ",caps)
        self.assertEqual(a[2],b[2]); self.assertNotEqual(a[1],b[1])
