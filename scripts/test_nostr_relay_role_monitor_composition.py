import unittest
from analyze_nostr_relay_role_monitor_composition import cases,evaluate

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
