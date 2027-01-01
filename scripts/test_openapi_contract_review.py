import unittest
from analyze_openapi_contract_review import classify,evaluate
class TestContract(unittest.TestCase):
    def test_fixture(self):
        for name,got,expected in evaluate():
            with self.subTest(name=name): self.assertEqual(got,expected)
    def test_patch_invariance(self):
        self.assertEqual(classify('3.1.0','v1',['/research/{id}']),classify('3.1.1','v2',['/research/{id}']))
    def test_order_independence(self):
        p=['/{group}/now','/research/{id}']
        self.assertEqual(classify('3.1.1','v1',p),'hold')
        self.assertEqual(classify('3.1.1','v1',p[::-1]),'hold')
