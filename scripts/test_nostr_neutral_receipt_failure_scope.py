import unittest
from analyze_nostr_neutral_receipt_failure_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_mock_failure(self):
        from unittest.mock import patch
        with patch("analyze_nostr_neutral_receipt_failure_scope.prior",side_effect=ValueError("synthetic-secret")):
            self.assertEqual(evaluate(cases()[0]),{"status":"hold","authority":False})
