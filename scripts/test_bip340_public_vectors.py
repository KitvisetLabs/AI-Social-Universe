import json,unittest
from pathlib import Path
from research_bip340_reference_verify import run_vectors,schnorr_verify
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class PublicVectorTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'bip340_public_verification_vectors.json').read_text())
    def test_official_vectors(self):
        r=run_vectors(self.d)
        self.assertEqual(r['verified_public_vectors'],19)
        self.assertEqual(r['counts']['shape_pass_but_expected_negative'],10)
        self.assertEqual(r['live_authentications'],0)
    def test_no_secrets(self):
        self.assertTrue(all(set(x)=={'index','pubkey_hex','message_hex','signature_hex','expected'} for x in self.d['vectors']))
    def test_invalid_public_length(self):
        with self.assertRaises(ValueError):schnorr_verify(b'',b'',bytes(64))
    def test_invalid_signature_length(self):
        with self.assertRaises(ValueError):schnorr_verify(b'',bytes(32),b'')
