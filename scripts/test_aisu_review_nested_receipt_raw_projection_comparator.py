import unittest
from analyze_aisu_review_nested_receipt_raw_projection_comparator import load,run
class Control(unittest.TestCase):
    def test_exact(self):
        f=load();self.assertEqual(run(f),f['expected'])
if __name__=='__main__':unittest.main()
