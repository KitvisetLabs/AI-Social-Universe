import unittest
from analyze_wp_plugin_release_evidence import at_least,classify,evaluate
class TestRelease(unittest.TestCase):
    def test_fixture(self):
        for name,got,expected in evaluate():
            with self.subTest(name=name): self.assertEqual(got,expected)
    def test_not_lexicographic(self):
        self.assertTrue(at_least('6.10','6.9'))
        self.assertFalse('6.10' > '6.9')
        self.assertFalse(at_least('6.9','6.10'))
    def test_minimum_not_runtime(self):
        self.assertEqual(classify('1.0','1.0','6.8','8.2','6.9','8.3',True),'marked-only')
