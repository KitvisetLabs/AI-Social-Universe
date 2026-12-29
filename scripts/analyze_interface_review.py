"""Offline review-matrix analysis, NOT authorization, signature verification, or deployment."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def report(registry, fixtures):
    modules = {m['id']: m for m in registry['modules']}
    if len(modules) != 17:
        raise ValueError('Expected 17 unique modules')
    layers = {}
    def visit(mid, stack=()):
        if mid in stack:
            raise ValueError('Dependency cycle')
        if mid in layers:
            return layers[mid]
        m = modules[mid]
        deps = m['proposed_dependency_ids']
        for d in deps:
            if d not in modules or modules[d]['earliest_phase'] > m['earliest_phase']:
                raise ValueError('Missing or later-phase prerequisite')
        layers[mid] = 1 + max((visit(d, stack + (mid,)) for d in deps), default=-1)
        return layers[mid]
    for mid in modules:
        visit(mid)
    contracts = {c['id']: c for c in registry['contracts']}
    coverage = {cid: set() for cid in contracts}
    seen = set()
    counts = {'fixture_blocked': 0, 'fixture_prerequisites_marked_only': 0}
    for case in fixtures['cases']:
        if case['id'] in seen:
            raise ValueError('duplicate case')
        seen.add(case['id'])
        c = contracts[case['contract']]
        if c['publication_allowed'] is not False:
            raise ValueError('design-only scope violated')
        gates = set(c['gates'])
        assertions = case['assertions']
        if not set(assertions) <= gates:
            raise ValueError('unknown gate')
        missing = gates - assertions.keys()
        not_true = {g for g in assertions if assertions[g] is not True}
        outcome = 'fixture_blocked' if missing or not_true else 'fixture_prerequisites_marked_only'
        if case['expected'] != outcome:
            raise ValueError('fixture mismatch: ' + case['id'])
        coverage[c['id']].add((frozenset(missing), frozenset(not_true)))
        counts[outcome] += 1
    for cid,c in contracts.items():
        required = {(frozenset(),frozenset())}
        for g in c['gates']:
            required |= {(frozenset({g}),frozenset()),(frozenset(),frozenset({g}))}
        if not required <= coverage[cid]:
            raise ValueError('incomplete negative controls: ' + cid)
    return {'module_layers': dict(sorted(layers.items())), 'counts': counts,
            'publication_allowed': False, 'runtime_evidence': False}
if __name__ == '__main__':
    base = ROOT / 'research/architecture'
    print(json.dumps(report(json.loads((base/'module_registry.json').read_text()),
        json.loads((base/'interface_review_cases.json').read_text())), indent=2))
