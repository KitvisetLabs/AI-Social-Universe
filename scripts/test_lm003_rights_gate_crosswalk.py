import unittest
from analyze_lm003_rights_gate_crosswalk import classify,evaluate
class TestRights(unittest.TestCase):
    def test_fixture(self):
        for name,got,expected in evaluate():
            with self.subTest(name=name): self.assertEqual(got,expected)
    def test_identity_not_rights(self):
        c=[True,True,None,True,True]
        self.assertEqual(classify('CLEARED',c,True),'hold')
        self.assertEqual(classify('CLEARED',c,False),'hold')
    def test_revocation(self):
        self.assertEqual(classify('REVOKED',[True]*5,False),'hold')
