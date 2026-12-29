"""Regression tests for architecture traceability; no live services."""
import copy
import json
import unittest
from validate_module_registry import REGISTRY, BLUEPRINT, validate

DATA = json.loads(REGISTRY.read_text(encoding="utf-8"))
TEXT = BLUEPRINT.read_text(encoding="utf-8")

class ModuleRegistryTests(unittest.TestCase):
    def test_source_module_order_and_count(self):
        self.assertEqual(validate(DATA, TEXT), [])
        self.assertEqual(len(DATA["modules"]), 17)
        self.assertEqual(len(DATA["contracts"]), 4)

    def test_missing_module_rejected(self):
        data = copy.deepcopy(DATA)
        data["modules"].pop()
        self.assertTrue(validate(data, TEXT))

    def test_duplicate_id_rejected(self):
        data = copy.deepcopy(DATA)
        data["modules"][1]["id"] = data["modules"][0]["id"]
        self.assertTrue(validate(data, TEXT))

    def test_false_production_status_rejected(self):
        data = copy.deepcopy(DATA)
        data["modules"][0]["evidence_status"] = "implemented"
        self.assertTrue(validate(data, TEXT))

    def test_false_offline_evidence_rejected(self):
        data = copy.deepcopy(DATA)
        data["modules"][0]["evidence_status"] = "offline_fixture_partial"
        self.assertTrue(validate(data, TEXT))

    def test_unknown_module_reference_rejected(self):
        data = copy.deepcopy(DATA)
        data["modules"][0]["proposed_dependency_ids"] = ["wrong"]
        self.assertTrue(validate(data, TEXT))

    def test_missing_rights_attribution_rejected(self):
        data = copy.deepcopy(DATA)
        del data["modules"][0]["sources"][0]["license_note"]
        self.assertTrue(validate(data, TEXT))

    def test_draft_contract_cannot_publish(self):
        data = copy.deepcopy(DATA)
        data["contracts"][0]["publication_allowed"] = True
        self.assertTrue(validate(data, TEXT))

if __name__ == "__main__":
    unittest.main()
