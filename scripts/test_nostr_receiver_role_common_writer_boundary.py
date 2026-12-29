import unittest
from analyze_nostr_receiver_role_common_writer_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_negative_no_prior(self):
        from unittest.mock import patch
        for r in cases()[1:]:
            with patch("analyze_nostr_receiver_role_common_writer_boundary.prior",side_effect=AssertionError("unexpected prior")):
                self.assertEqual(evaluate(r),r["expect"])
    def test_same_content_two_directories(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from analyze_nostr_receiver_role_common_writer_boundary import create_markers
        with TemporaryDirectory() as a,TemporaryDirectory() as b:
            self.assertEqual(create_markers(Path(a)),create_markers(Path(b)))
