"""Artificial WordPress-like graph checks, no REST calls, content, authorization or federation."""
import json
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
def report(d):
    posts={(x['host'],x['id']):x for x in d['posts']}
    comments={(x['host'],x['id']):x for x in d['comments']}
    if len(comments)!=len(d['comments']) or len(posts)!=len(d['posts']):
        raise ValueError('duplicate local identity')
    def safe_shape(r,seen=()):
        key=(r['host'],r['id'])
        if key in seen:return False
        post=posts.get((r['host'],r['post']))
        if not post or post.get('status')!='publish' or post.get('protected') is not False:return False
        if r.get('status')!='approved' or type(r.get('parent')) is not int or r['parent']<0:return False
        if r['parent']==0:return True
        parent=comments.get((r['host'],r['parent']))
        return bool(parent and parent['post']==r['post'] and safe_shape(parent,seen+(key,)))
    counts={'shape_consistent':0,'hold':0}
    for r in d['comments']:
        outcome='shape_consistent' if safe_shape(r) else 'hold'
        if outcome!=r['expect']:raise ValueError('fixture shape mismatch')
        counts[outcome]+=1
    if counts!=d['expected']:raise ValueError('count mismatch')
    return {'counts':counts,'exported_comments':0,'live_hosts':0,'authorization_checks':0}
if __name__=='__main__':
    print(json.dumps(report(json.loads((BASE/'wordpress_comment_graph_fixture.json').read_text())),indent=2))
