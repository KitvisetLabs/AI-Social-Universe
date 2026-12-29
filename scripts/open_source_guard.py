#!/usr/bin/env python3
"""Deterministic repository-record checks; not a legal or full license scanner."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "LICENSE": ("Apache License", "Version 2.0, January 2004",
                "TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION",
                "END OF TERMS AND CONDITIONS"),
    "LICENSE-MIGRATION-PROPOSAL.md": ("Apache-2.0", "MITNC-1.1"),
    "OPEN_SOURCE_PRINCIPLES.md": ("observable conduct", "relevant evidence"),
    "NOTICE": ("Apache License, Version 2.0", "Third-party materials:"),
    "docs/OPEN_SOURCE_PROTECTION_SYSTEM.md": ("Incident workflow",),
    "THIRD_PARTY_NOTICES.md": ("Third-Party Notices",),
    "PROVENANCE.yml": ("schema_version: 1",),
}

def check_records(records):
    errors = []
    for rel, markers in REQUIRED.items():
        content = records.get(rel)
        if content is None:
            errors.append(f"Missing or unreadable required record: {rel}")
            continue
        for marker in markers:
            if marker not in content:
                errors.append(f"Expected marker {marker!r} not found in {rel}")
    license_text = records.get("LICENSE", "")
    if license_text and (
        not license_text.lstrip().startswith("Apache License")
        or "LicenseRef-MITNC-1.1" in license_text
    ):
        errors.append("Root LICENSE must contain the current Apache-2.0 text, not the historical MITNC-1.1 terms")
    migration = records.get("LICENSE-MIGRATION-PROPOSAL.md", "")
    if migration and (
        "Apache License 2.0 adopted" not in migration
        or "not OSI" not in migration
    ):
        errors.append("Migration record must identify current Apache-2.0 adoption and historical MITNC-1.1 non-OSI status")
    principles = records.get("OPEN_SOURCE_PRINCIPLES.md", "")
    if principles and not any(
        heading in principles
        for heading in ("Fair and evidence-based enforcement", "Fair and evidence-based handling")
    ):
        errors.append("Principles must retain an explicit fair and evidence-based section")
    return errors

def main():
    records = {}
    for rel in REQUIRED:
        path = ROOT / rel
        try:
            records[rel] = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            # Missing or malformed UTF-8 is a failed check, not a traceback.
            continue
    errors = check_records(records)
    if errors:
        print("OPEN SOURCE RECORD CHECK: FAILED")
        for item in errors:
            print(f" - {item}")
        return 1
    print("OPEN SOURCE RECORD CHECK: PASSED")
    print("Core policy, current license, historical migration, third-party and provenance records are present.")
    print("LIMITATION: this documentation-integrity check does not establish ownership, audit every dependency, detect copying, or determine anyone's beliefs or eligibility.")
    if 'audit_status: "template_only_not_yet_audited"' in records["PROVENANCE.yml"]:
        print("ACTION REQUIRED: complete PROVENANCE.yml and THIRD_PARTY_NOTICES.md before claiming a full provenance audit.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
