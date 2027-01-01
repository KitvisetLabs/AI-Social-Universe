import json, unittest
from pathlib import Path
from analyze_aisu_review_independent_metadata_payload_context_witness import result
class Comparator(unittest.TestCase):
    def test_counts(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_independent_metadata_payload_context_witness_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
