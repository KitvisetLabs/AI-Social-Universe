"""Offline invented metadata gates; invokes only PHP builtin version_compare.
WP contributors handbook/header/validate_plugin_requirements, read 2026-12-29.
https://developer.wordpress.org/plugins/wordpress-org/how-your-readme-txt-works/
https://developer.wordpress.org/reference/functions/validate_plugin_requirements/
No WordPress code copied or loaded.
"""
import json
import re
import subprocess
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'research/architecture/wp_plugin_release_evidence.json'
def numeric(v):
    return isinstance(v,str) and re.fullmatch(r'[0-9]+(?:\.[0-9]+){1,2}',v) is not None
def at_least(a,b):
    if not numeric(a) or not numeric(b):
        return False
    r=subprocess.run(['php','-r','echo version_compare($argv[1], $argv[2], ">=") ? "yes" : "no";',a,b],
                     capture_output=True,text=True,check=True)
    return r.stdout=='yes'
def classify(tag,main,wp_min,php_min,wp,php,deps):
    if not numeric(tag) or not numeric(main) or tag!=main:
        return 'hold'
    if not at_least(wp,wp_min) or not at_least(php,php_min) or deps is not True:
        return 'hold'
    return 'marked-only'
def evaluate():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_WP_installation','actual_plugin','actual_runtime_compatibility'))
    return [(r[0],classify(*r[1:-1]),r[-1]) for r in d['cases']]
if __name__=='__main__':
    print(subprocess.check_output(['php','--version'],text=True).splitlines()[0])
    for name,got,expected in evaluate():
        print(name,got)
        assert got==expected
