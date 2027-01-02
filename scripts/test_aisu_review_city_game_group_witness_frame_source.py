import json,unittest
from pathlib import Path
from analyze_aisu_review_city_game_group_witness_frame_source import result
class Comparator(unittest.TestCase):
    def test_exact(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_city_game_group_witness_frame_source_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
        self.assertIsNone(f["actual_decision"])
