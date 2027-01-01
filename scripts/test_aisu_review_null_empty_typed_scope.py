import unittest
from analyze_aisu_review_null_empty_typed_scope import analyze,load

class TestTypes(unittest.TestCase):
    def test_controls(self):
        a=analyze(load())
        self.assertEqual(a["int_zero"],(True,True,True,True))
        self.assertEqual(a["co_bool_false"],(True,True,True,False))
        self.assertEqual(a["co_empty_string"],(True,True,False,False))
        self.assertEqual(a["co_null"],(True,True,False,False))
        self.assertEqual(a["co_absent"],(True,False,False,False))
        self.assertEqual(a["co_string_zero"],(True,True,False,False))
        self.assertEqual(sum(v[3] for v in a.values()),1)
