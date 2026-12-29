import json,unittest
from pathlib import Path
from analyze_nostr_event_binding import analyze,event_id,review
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
class BindingTest(unittest.TestCase):
    def setUp(self):
        self.p=json.loads((BASE/'event_binding_negative_fixture.json').read_text())
        self.v=json.loads((BASE/'bip340_public_verification_vectors.json').read_text())
    def test_actual_negatives(self):
        r=analyze(self.p,self.v)
        self.assertTrue(r['public_vector_signature_valid'])
        self.assertEqual(r['correct_event_id_wrong_signature'],'signature_mismatch')
        self.assertEqual(r['valid_signature_on_wrong_claimed_id'],'id_mismatch')
        self.assertEqual(r['fixture_exports'],0)
    def test_wrong_control(self):
        self.p['vector_index']=5
        with self.assertRaisesRegex(ValueError,'positive control'):analyze(self.p,self.v)
    def test_mutation(self):
        self.p['expected']['tampered_content']='math_only_pass_not_authorized'
        with self.assertRaisesRegex(ValueError,'mismatch'):analyze(self.p,self.v)
