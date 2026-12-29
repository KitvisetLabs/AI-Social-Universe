"""Compare actual PHP CLI encoding modes against independent Python and prior Node fixture."""
import json, subprocess
from pathlib import Path
from analyze_nip01_canonical_utf8 import py_results
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'research/architecture'
def compare_php():
    fixture=json.loads((BASE/'canonical_utf8_fixture.json').read_text())
    control=json.loads((BASE/'php_serialization_controls.json').read_text())
    py=py_results({'cases':fixture['cases']+[control['extra_case']]})
    result=json.loads(subprocess.check_output(['php',str(ROOT/'scripts/analyze_php_nip01_utf8.php')],text=True))
    php=result['cases']
    if set(php)!=set(py):raise ValueError('case mismatch')
    if any({k:r[k] for k in ('hex','sha256')}!=py[i] for i,r in php.items()):
        raise ValueError('explicit PHP bytes/hash mismatch')
    defaults=sorted(i for i,r in php.items() if r['default_sha256']!=py[i]['sha256'])
    if defaults!=control['expected_default_mismatch']:raise ValueError('default mismatch regression')
    js=json.loads(subprocess.check_output(['node',str(ROOT/'scripts/analyze_nip01_canonical_utf8.mjs')],text=True))
    if any(js[i]!=py[i] for i in js):raise ValueError('prior Node regression')
    return {'php':result['php'],'explicit_php_python_cases':len(py),'node_prior_cases':len(js),
            'default_mismatch_cases':defaults,'wordpress_installed':False,'published':0}
if __name__=='__main__':
    print(json.dumps(compare_php(),indent=2))
