import unittest
from analyze_aisu_review_typed_witness_source_kind_revision import load,run
class Control(unittest.TestCase):
    def test_exact(self):
        f=load();self.assertEqual(run(f),f.get('counts',f.get('expected')))
if __name__=='__main__':unittest.main()
