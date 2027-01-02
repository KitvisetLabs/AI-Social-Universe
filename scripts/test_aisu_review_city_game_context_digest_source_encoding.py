import json,unittest
from pathlib import Path
from analyze_aisu_review_city_game_context_digest_source_encoding import result
class Comparator(unittest.TestCase):
    def test_exact(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_city_game_context_digest_source_encoding_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
        self.assertIsNone(f["actual_decision"])
