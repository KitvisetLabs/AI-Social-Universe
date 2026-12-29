#!/usr/bin/env python3
"""Offline architecture traceability validation; no host, API, identity or security implementation."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "architecture" / "module_registry.json"
BLUEPRINT = ROOT / "MASTER-TECHNICAL-BLUEPRINT.md"
SOURCE_FIELDS = {"creator", "url", "version", "license_note", "accessed", "point"}
STATUSES = {"proposed", "offline_fixture_partial"}


def canonical_names(text):
    section = text.split("Target modules:", 1)[1].split("Modules may be separately deployable", 1)[0]
    return re.findall(r"^\d+\. (.+)$", section, flags=re.M)


def source_ok(source):
    return isinstance(source, dict) and SOURCE_FIELDS <= source.keys() and all(
        isinstance(source[k], str) and source[k].strip() for k in SOURCE_FIELDS
    ) and source["url"].startswith("https://")


def validate(record, blueprint_text):
    errors = []
    modules = record["modules"]
    if [m["name"] for m in modules] != canonical_names(blueprint_text):
        errors.append("canonical module list/order mismatch")
    ids = {m["id"] for m in modules}
    if len(ids) != len(modules):
        errors.append("duplicate module ID")
    if record.get("status") != "architecture_traceability_fixture_not_implementation":
        errors.append("artifact status must not claim implementation")
    for m in modules:
        mid = m["id"]
        if m.get("evidence_status") not in STATUSES:
            errors.append(f"{mid}: unsupported implementation claim")
        if m.get("evidence_status") == "offline_fixture_partial" and mid != "M02":
            errors.append(f"{mid}: unsupported offline evidence assignment")
        if mid == "M02" and m.get("evidence_status") != "offline_fixture_partial":
            errors.append("M02: existing R01 evidence boundary lost")
        if not m.get("review_required") or not m.get("gates"):
            errors.append(f"{mid}: review/gate missing")
        if not m.get("sources") or not all(source_ok(s) for s in m["sources"]):
            errors.append(f"{mid}: source attribution incomplete")
        if not m.get("scope") or not m.get("next_acceptance") or not m.get("proposed_runtime_boundary"):
            errors.append(f"{mid}: scope/runtime/acceptance required")
        if type(m.get("earliest_phase")) is not int or not 0 <= m["earliest_phase"] <= 8:
            errors.append(f"{mid}: invalid planning phase")
        dep = m.get("proposed_dependency_ids", [])
        if mid in dep or not set(dep) <= ids:
            errors.append(f"{mid}: invalid dependency reference")
    seen = set()
    for c in record["contracts"]:
        cid = c["id"]
        if cid in seen:
            errors.append(f"{cid}: duplicate contract")
        seen.add(cid)
        if c.get("source") not in ids or c.get("target") not in ids or c.get("source") == c.get("target"):
            errors.append(f"{cid}: invalid source/target")
        if c.get("state") != "design_only" or c.get("publication_allowed") is not False:
            errors.append(f"{cid}: draft contract must not enable publication")
        if not all(c.get(k) for k in ("fields", "gates", "source_refs")):
            errors.append(f"{cid}: fields/gates/source required")
        elif not all(source_ok(s) for s in c["source_refs"]):
            errors.append(f"{cid}: source attribution incomplete")
    return errors


def main():
    record = json.loads(REGISTRY.read_text(encoding="utf-8"))
    errors = validate(record, BLUEPRINT.read_text(encoding="utf-8"))
    if errors:
        print("\n".join(errors))
        return 1
    print(f"AISU module traceability: {len(record['modules'])} canonical modules, {len(record['contracts'])} draft interfaces")
    print("16 proposed modules, 1 partial offline fixture, 0 production implementation claims")
    return 0

if __name__ == "__main__":
    sys.exit(main())
