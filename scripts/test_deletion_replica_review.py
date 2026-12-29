import json
import unittest
from analyze_deletion_replica_review import FIXTURE,classify
class TestDeletionReview(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]): self.assertEqual(classify(c),c["expected"])
    def test_no_erasure_inference(self):
        c={"author_marked":True,"signature_marked":True,"target_kind":1,"observed_copies":["not_seen"]*10}
        self.assertEqual(classify(c),"request_shape_marked_no_erasure_claim")
    def test_no_truthy_shortcut(self):
        self.assertEqual(classify({"author_marked":1,"signature_marked":True,"target_kind":1}),"hold")
