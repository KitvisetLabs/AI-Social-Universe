import unittest
from analyze_php_nip01_utf8 import compare_php
class PHPSerializationTest(unittest.TestCase):
    def test_reference(self):
        r=compare_php()
        self.assertEqual((r['explicit_php_python_cases'],r['node_prior_cases']),(8,7))
        self.assertEqual(len(r['default_mismatch_cases']),6)
        self.assertIn('slash',r['default_mismatch_cases'])
        self.assertFalse(r['wordpress_installed'])
        self.assertEqual(r['published'],0)
