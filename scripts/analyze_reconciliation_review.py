"""Offline artificial consistency review; not payment settlement or entitlement."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def reconcile(records):
    seen={}; totals={}; duplicates=0
    for r in records:
        key=(r['host'],r['event'])
        if r['unit']!='CU' or type(r['amount']) is not int or r['amount']<=0 or r['type'] not in ('credit','reversal'):
            raise ValueError('invalid synthetic observation')
        if key in seen:
            if seen[key]!=r:raise ValueError('conflicting duplicate')
            duplicates+=1
            continue
        seen[key]=r
        delta=r['amount'] if r['type']=='credit' else -r['amount']
        total=totals.get(r['host'],0)+delta
        if total<0:raise ValueError('reversal exceeds observed amount')
        totals[r['host']]=total
    return {'host_totals':totals,'duplicates':duplicates,'actual_transactions':0}
def analyze(d):
    r=reconcile(d['scenario']['records'])
    if r!=d['scenario']['expected']:raise ValueError('fixture mismatch')
    return r
if __name__=='__main__':
    b=ROOT/'research/architecture'
    print(json.dumps(analyze(json.loads((b/'reconciliation_review_fixture.json').read_text())),indent=2))
