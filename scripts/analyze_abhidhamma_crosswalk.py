"""Check crosswalk coverage and artificial fee arithmetic, never authorize payments."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def comparison(row):
    vals=[row[k] for k in ('base_cu','host_fee_cu','other_fee_cu','disclosed_total_cu','charged_total_cu')]
    if None in vals:
        return 'incomplete'
    if any(type(v) is not int or v < 0 for v in vals):
        raise ValueError('invalid artificial amount')
    return 'arithmetic_matches' if sum(vals[:3])==vals[3]==vals[4] else 'arithmetic_mismatch'
def analyze(registry,study):
    original={m['id']:m for m in registry['modules']}
    seen=set()
    for m in study['modules']:
        mid=m['id']
        if mid in seen or mid not in original or original[mid]['name']!=m['name']:
            raise ValueError('module coverage')
        seen.add(mid)
        if m['technical_approval'] or m['evidence_status']!=original[mid]['evidence_status']:
            raise ValueError('technical gate/evidence changed')
        src=m['canon_source']
        if src not in study['sources'] or not all(src.get(k) for k in ('creator','url','locator','version','license','accessed')):
            raise ValueError('canonical source attribution')
        if not all(m.get(k) for k in ('research_question','ethical_design_dependency','proposed_observable_test','technical_gate_not_replaced')):
            raise ValueError('missing research crosswalk')
    if seen!=set(original) or len(seen)!=17:
        raise ValueError('module coverage')
    counts={'arithmetic_matches':0,'arithmetic_mismatch':0,'incomplete':0}
    for r in study['synthetic_comparison']['cases']:
        o=comparison(r)
        if o!=r['expected']:
            raise ValueError('fixture outcome')
        counts[o]+=1
    return {'modules':len(seen),'fee_cases':counts,'technical_approvals':0,'actual_transactions':0}
if __name__=='__main__':
    b=ROOT/'research/architecture'
    print(json.dumps(analyze(json.loads((b/'module_registry.json').read_text()),
      json.loads((b/'abhidhamma_research_crosswalk.json').read_text())),indent=2))
