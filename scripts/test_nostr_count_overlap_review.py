import unittest
from analyze_nostr_count_overlap_review import cases,evaluate,merge_registers

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_sparse_registers(self):
        a=bytes([1,4]+[0]*254)
        b=bytes([3,2]+[0]*254)
        self.assertEqual(merge_registers(a,b,True),bytes([3,4]+[0]*254))
        self.assertIsNone(merge_registers(a,b,False))
        self.assertIsNone(merge_registers(a,b[:-1],True))
