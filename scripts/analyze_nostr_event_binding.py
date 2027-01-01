"""Offline cross-check. Educational BIP340 reference only, NOT authentication or production."""
import json, hashlib
from pathlib import Path
from aisu_nostr_fixture import parse_event, FixtureRejected
from research_bip340_reference_verify import schnorr_verify
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
def byte_event(event):
    return json.dumps(event,ensure_ascii=False,separators=(',',':')).encode()
def event_id(e):
    return hashlib.sha256(json.dumps([0,e['pubkey'],e['created_at'],e['kind'],e['tags'],e['content']],ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def review(event):
    try:
        parsed=parse_event(byte_event(event))
    except FixtureRejected as ex:
        return str(ex)
    ok=schnorr_verify(bytes.fromhex(parsed['id']),bytes.fromhex(parsed['pubkey']),bytes.fromhex(parsed['sig']))
    return 'math_only_pass_not_authorized' if ok else 'signature_mismatch'
def analyze(plan,vectors):
    v=next(v for v in vectors['vectors'] if v['index']==plan['vector_index'])
    if not v['expected'] or len(bytes.fromhex(v['message_hex']))!=32:raise ValueError('wrong positive control')
    e={**plan['artificial_event_fields'],'pubkey':v['pubkey_hex'].lower(),'sig':v['signature_hex'].lower()}
    e['id']=event_id(e)
    claimed={**e,'id':v['message_hex'].lower()}
    result={'public_vector_signature_valid':schnorr_verify(bytes.fromhex(v['message_hex']),bytes.fromhex(v['pubkey_hex']),bytes.fromhex(v['signature_hex'])),
            'correct_event_id_wrong_signature':review(e),'valid_signature_on_wrong_claimed_id':review(claimed),
            'tampered_content':review({**e,'content':e['content']+' changed'}),'fixture_exports':0}
    if result!=plan['expected']:raise ValueError('conjunctive fixture mismatch')
    return result
if __name__=='__main__':
    def get(n):return json.loads((BASE/n).read_text())
    print(json.dumps(analyze(get('event_binding_negative_fixture.json'),get('bip340_public_verification_vectors.json')),indent=2))
