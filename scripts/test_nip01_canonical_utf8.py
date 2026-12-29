import json,unittest,unicodedata
from pathlib import Path
from analyze_nip01_canonical_utf8 import compare,py_results
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class CanonicalTest(unittest.TestCase):
    def test_cross_engine(self):
        r=compare()
        self.assertEqual(r['matching_cases'],7)
        self.assertTrue(r['normalization_distinct'])
        self.assertEqual(r['published'],0)
    def test_normalization_control(self):
        d=json.loads((BASE/'canonical_utf8_fixture.json').read_text())
        a=next(x['event']['content'] for x in d['cases'] if x['id']=='nfc')
        b=next(x['event']['content'] for x in d['cases'] if x['id']=='nfd')
        self.assertNotEqual(a,b)
        self.assertEqual(unicodedata.normalize('NFC',b),a)
        r=py_results(d)
        self.assertNotEqual(r['nfc']['sha256'],r['nfd']['sha256'])
    def test_escape(self):
        r=py_results(json.loads((BASE/'canonical_utf8_fixture.json').read_text()))
        text=bytes.fromhex(r['escapes']['hex']).decode()
        for escaped in ('\\n','\\r','\\t','\\b','\\f','\\\\','\\"'):
            self.assertIn(escaped,text)
