"""Original local WXR-like metadata fixture; not WP exporter/importer or untrusted XML parser.
Sources: https://developer.wordpress.org/reference/functions/export_wp/
https://developer.wordpress.org/cli/commands/export/
https://developer.wordpress.org/playground/handbook/guides/import-content-with-blueprints/
"""
import json
import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'research/architecture/wp_wxr_portability_review.json'
NS={'wp':'https://wordpress.org/export/1.2/'}
def review(d):
    records=[]
    statuses={}
    for host,xml in sorted(d['sources_xml'].items()):
        # only repository-owned tiny fixtures, never remote or user XML
        if '<!' in xml or len(xml)>2000: raise ValueError('outside fixture')
        root=ET.fromstring(xml)
        seen=set()
        for item in root.findall('./channel/item'):
            n=int(item.findtext('wp:post_id',namespaces=NS))
            typ=item.findtext('wp:post_type',namespaces=NS)
            if n in seen: raise ValueError('duplicate host-local id')
            seen.add(n)
            records.append([host,n,typ])
            if typ=='attachment':
                url=item.findtext('wp:attachment_url',namespaces=NS)
                if url!=f'https://{host}.invalid/media.txt': raise ValueError('outside fixture URL')
                blob=d['companion_fixture_bytes'][host].get(str(n))
                expected=d['expected_sha256'][host].get(str(n))
                statuses[f'{host}:{n}']='hold-missing-bytes' if blob is None else (
                    'marked-byte-match' if hashlib.sha256(blob.encode()).hexdigest()==expected else 'hold-hash-mismatch')
    return records,statuses
def load():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_export','actual_import','actual_site_restore','actual_permission'))
    return d
if __name__=='__main__':
    d=load()
    result=review(d)
    print(result)
    assert result==(d['records_expected'],d['expected_status'])
