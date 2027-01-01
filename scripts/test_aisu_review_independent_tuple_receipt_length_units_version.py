import json, unittest
from pathlib import Path
from analyze_aisu_review_independent_tuple_receipt_length_units_version import result
class Comparator(unittest.TestCase):
    def test_counts(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_independent_tuple_receipt_length_units_version_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
