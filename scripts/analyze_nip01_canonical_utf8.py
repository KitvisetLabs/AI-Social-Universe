"""Offline cross-engine canonical UTF-8 serialization comparison. No authentication."""
import hashlib,json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'research/architecture'
def py_results(fixture):
    result={}
    for r in fixture['cases']:
        e=r['event']
        serial=json.dumps([0,e['pubkey'],e['created_at'],e['kind'],e['tags'],e['content']],separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf8')
        result[r['id']]={'hex':serial.hex(),'sha256':hashlib.sha256(serial).hexdigest()}
    return result
def compare():
    fixture=json.loads((BASE/'canonical_utf8_fixture.json').read_text())
    py=py_results(fixture)
    js=json.loads(subprocess.check_output(['node',str(ROOT/'scripts/analyze_nip01_canonical_utf8.mjs')],text=True))
    if py!=js:raise ValueError('cross-language bytes/hash mismatch')
    if len(py)!=7 or py['nfc']['sha256']==py['nfd']['sha256']:raise ValueError('normalization control mismatch')
    return {'matching_cases':len(py),'normalization_distinct':True,'python':sys.version.split()[0],
            'node':subprocess.check_output(['node','--version'],text=True).strip(),'verified_signatures':0,'published':0}
if __name__=='__main__':
    print(json.dumps(compare(),indent=2))
