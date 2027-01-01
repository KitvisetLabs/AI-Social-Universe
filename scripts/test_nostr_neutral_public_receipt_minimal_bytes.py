import unittest
from analyze_nostr_neutral_public_receipt_minimal_bytes import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_projection_adverse(self):
        from unittest.mock import patch
        with patch("analyze_nostr_neutral_public_receipt_minimal_bytes.prior",return_value={"public":{"status":"approve","authority":True,"private":"synthetic"},"private_test_reads":999}):
            self.assertEqual(evaluate(cases()[0]),{"status":"hold","authority":False})
