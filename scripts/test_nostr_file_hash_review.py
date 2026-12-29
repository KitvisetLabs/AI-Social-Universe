import unittest
from analyze_nostr_file_hash_review import evaluate,classify
class TestHashReview(unittest.TestCase):
    def test_fixture(self):
        for name,got,expected in evaluate():
            with self.subTest(name=name): self.assertEqual(got,expected)
    def test_equal_size_does_not_prove_hash(self):
        self.assertEqual(len(b'hello'),len(b'jello'))
        import hashlib
        self.assertNotEqual(hashlib.sha256(b'hello').digest(),hashlib.sha256(b'jello').digest())
    def test_utf8_bytes_not_codepoints(self):
        import hashlib
        text='ไทย'
        digest=hashlib.sha256(text.encode()).hexdigest()
        self.assertEqual(classify(text,text,digest,digest,9,'text/plain'),'marked-byte-match')
        self.assertEqual(classify(text,text,digest,digest,3,'text/plain'),'hold')
