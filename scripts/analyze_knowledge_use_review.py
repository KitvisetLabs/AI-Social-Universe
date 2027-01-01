"""Offline artificial checklist semantics; never use as a permission or payment engine."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def shape(c):
    action=c['action']
    keys={'read':['read'],'train':['read','train'],'export':['read','share']}.get(action)
    if keys is None:return 'hold'
    if all(c.get(k) is True for k in keys+['source_rights_marked','budget_known','within_budget']):
        return 'checklist_marked_only'
    return 'hold'
def analyze(d):
    counts={'checklist_marked_only':0,'hold':0}
    for c in d['cases']:
        o=shape(c)
        if o!=c['expected']:raise ValueError('fixture outcome mismatch')
        counts[o]+=1
    return {'counts':counts,'actual_authorizations':0,'training_jobs':0,'charged_transactions':0,'published':0}
if __name__=='__main__':
    b=ROOT/'research/architecture'
    print(json.dumps(analyze(json.loads((b/'knowledge_use_review_fixture.json').read_text())),indent=2))
