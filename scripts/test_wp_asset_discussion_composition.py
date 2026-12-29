import unittest
from analyze_wp_asset_discussion_composition import evaluate,classify,load_wxr,thread_results
class TestComposition(unittest.TestCase):
    def test_fixture(self):
        for name,got,expected in evaluate():
            with self.subTest(name=name): self.assertEqual(got,expected)
    def test_good_thread_not_enough(self):
        t={n:m for n,m,_ in thread_results()}
        self.assertEqual(classify(load_wxr(),t,'host-b',5,True,True,'nested'),'hold-asset')
    def test_good_asset_not_enough(self):
        t={n:m for n,m,_ in thread_results()}
        self.assertEqual(classify(load_wxr(),t,'host-a',5,True,True,'mixed-root-parent'),'hold-thread')
