import json, unittest
from pathlib import Path
from analyze_aisu_review_independent_frame_metadata_source_tuple_encoding import result
class Comparator(unittest.TestCase):
    def test_counts(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_independent_frame_metadata_source_tuple_encoding_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
