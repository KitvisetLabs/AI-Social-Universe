"""Compose offline R10/R11 checks using fabricated reference table, no events or authorization."""
import json
from pathlib import Path
from analyze_wordpress_comment_graph import report as graph_report
from analyze_nostr_marked_thread import check as check_mark
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
def evaluate(graph,plan):
    graph_report(graph) # independently check graph fixture before using declared expected labels
    refs={}
    seen=set()
    for r in plan['references']:
        key=(r['host'],r['type'],r['id'])
        if key in refs or r['fake_event_id'] in seen:raise ValueError('ambiguous synthetic reference')
        refs[key]=r
        seen.add(r['fake_event_id'])
    counts={'shape_matches':0,'held_graph':0,'held_missing_reference':0,'actual_exports':0}
    for row in graph['comments']:
        if row['expect']!='shape_consistent':
            counts['held_graph']+=1
            continue
        root=refs.get((row['host'],'post',row['post']))
        parent=root if row['parent']==0 else refs.get((row['host'],'comment',row['parent']))
        if not root or not parent or root['kind']!=1 or parent['kind']!=1:
            counts['held_missing_reference']+=1
            continue
        rootid=root['fake_event_id']; pid=parent['fake_event_id']
        markers=[['e',rootid,'','root']]
        if pid!=rootid:markers.append(['e',pid,'','reply'])
        if check_mark({'root':rootid,'parent':pid,'post_kind':1,'marked':markers})!='shape_matches':
            counts['held_missing_reference']+=1
        else:
            counts['shape_matches']+=1
    if counts!=plan['expected']:raise ValueError('integration fixture mismatch')
    return counts
if __name__=='__main__':
    def read(n):return json.loads((BASE/n).read_text())
    print(json.dumps(evaluate(read('wordpress_comment_graph_fixture.json'),read('wp_nostr_mapping_review_fixture.json')),indent=2))
