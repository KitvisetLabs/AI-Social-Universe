#!/usr/bin/env python3
"""Regression tests for the record guard. Run: python -m unittest discover -s scripts -p 'test_open_source_guard.py'"""
import unittest
from open_source_guard import REQUIRED, check_records

class RecordGuardTests(unittest.TestCase):
    def setUp(self):
        self.records = {path: "\n".join(markers) for path, markers in REQUIRED.items()}
        self.records["LICENSE-MIGRATION-PROPOSAL.md"] += "\nApache License 2.0 adopted\nHistorical MITNC-1.1 was not OSI-approved."
        self.records["OPEN_SOURCE_PRINCIPLES.md"] += "\nFair and evidence-based handling"

    def test_current_records_pass(self):
        self.assertEqual(check_records(self.records), [])
        self.records["OPEN_SOURCE_PRINCIPLES.md"] = self.records["OPEN_SOURCE_PRINCIPLES.md"].replace("handling", "enforcement")
        self.assertEqual(check_records(self.records), [])

    def test_missing_required_files_fail(self):
        for path in REQUIRED:
            with self.subTest(path=path):
                records = dict(self.records)
                del records[path]
                self.assertTrue(check_records(records))

    def test_historical_license_cannot_replace_apache(self):
        self.records["LICENSE"] += "\nLicenseRef-MITNC-1.1"
        self.assertTrue(check_records(self.records))

    def test_incomplete_current_migration_fails(self):
        self.records["LICENSE-MIGRATION-PROPOSAL.md"] = "Apache-2.0 MITNC-1.1"
        self.assertTrue(check_records(self.records))

    def test_fair_evidence_heading_required(self):
        self.records["OPEN_SOURCE_PRINCIPLES.md"] = "observable conduct; relevant evidence"
        self.assertTrue(check_records(self.records))

if __name__ == "__main__":
    unittest.main()
