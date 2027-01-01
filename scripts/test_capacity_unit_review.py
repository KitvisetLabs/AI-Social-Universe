import json
import unittest
from analyze_capacity_unit_review import FIXTURE,check
class TestCapacityUnits(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text())
        self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(check(c["size"],c["unit"],c["need_bytes"]),(c["expected_bytes"],c["expected"]))
    def test_nonintegers_and_unknown(self):
        for v in (None,-1,True,1.5):
            self.assertEqual(check(v,"GiB",1),(None,"hold"))
    def test_exact_byte_not_availability(self):
        self.assertEqual(check(1,"B",1),(1,"nominal_only_meets_toy_request"))
