"""Synthetic provenance graph preflight; no actual permissions or content ingestion."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def review(d):
    objs={r['id']:r for r in d['objects']}
    if len(objs)!=len(d['objects']):raise ValueError('duplicate entity')
    if d['publication_requested']:raise ValueError('publication not requested in fixture')
    def visit(i,anc=()):
        if i in anc:raise ValueError('derivation cycle')
        if i not in objs:raise ValueError('unknown source')
        x=objs[i]
        if not all(x.get(k) for k in ('version','lang','creator')):raise ValueError('incomplete metadata')
        if x['source_rights'] not in ('not_assessed','synthetic_reference_only') or x['read_consent']!='not_assessed' or x['training_consent']!='not_assessed':
            raise ValueError('unsupported consent or rights inference')
        if x['claimed_reproduced'] or x['evidence_kind'] not in ('source_reference','interpretation','hypothesis','synthetic_result','synthetic_metadata'):
            raise ValueError('unsupported evidence upgrade')
        for dep in x['derived_from']:visit(dep,anc+(i,))
        if x['type']=='translation':
            if len(x['derived_from'])!=1 or objs[x['derived_from'][0]]['lang']==x['lang']:
                raise ValueError('translation source/language missing')
    for i in objs:visit(i)
    return {'entities':len(objs),'derivation_edges':sum(len(r['derived_from']) for r in objs.values()),'actual_consent_grants':0,'actual_training':0,'published':0}
if __name__=='__main__':
    b=ROOT/'research/architecture'
    print(json.dumps(review(json.loads((b/'provenance_review_fixture.json').read_text())),indent=2))
