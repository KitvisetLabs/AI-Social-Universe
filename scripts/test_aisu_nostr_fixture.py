"""Offline fixture regression tests; all identities and event contents are synthetic."""
import copy
import json
import unittest
from pathlib import Path
from aisu_nostr_fixture import FixtureRejected, HostFixture, SCOPE, MAX_BYTES, parse_event

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "research" / "nostr" / "synthetic_event.json").read_text(encoding="utf-8"))
EXPECTED_ID = "27dd33adb2da1c539501fabbdc0b1115592e447369e3f393eb777da692a8f974"

def wire(event):
    return json.dumps(event, ensure_ascii=False).encode("utf-8")

class FixtureTests(unittest.TestCase):
    def test_digest_and_shape(self):
        self.assertEqual(parse_event(wire(FIXTURE))["id"], EXPECTED_ID)
        self.assertEqual(FIXTURE["sig"], "0" * 128)

    def test_two_hosts_and_duplicate(self):
        a, b = HostFixture("A"), HostFixture("B")
        for host in (a, b):
            first = host.stage(wire(FIXTURE), operator_scopes={SCOPE}, visibility="public")
            replay = host.stage(wire(FIXTURE), operator_scopes={SCOPE}, visibility="public")
            self.assertEqual(first["state"], "staged_fixture")
            self.assertEqual(replay["state"], "duplicate_fixture")
            self.assertEqual(first["signature_status"], "not_verified")
            self.assertFalse(first["public_eligible"])
            self.assertEqual(host.public_events(), [])

    def test_private_and_scope_fail_closed(self):
        h = HostFixture("A")
        with self.assertRaisesRegex(FixtureRejected, "nonpublic_denied"):
            h.stage(wire(FIXTURE), operator_scopes={SCOPE}, visibility="private")
        with self.assertRaisesRegex(FixtureRejected, "scope_denied"):
            h.stage(wire(FIXTURE), operator_scopes=set(), visibility="public")
        self.assertEqual(h.public_events(), [])
        self.assertEqual(h.stage(wire(FIXTURE), operator_scopes={SCOPE}, visibility="public")["state"], "staged_fixture")

    def test_tamper_digest(self):
        event = copy.deepcopy(FIXTURE)
        event["content"] += "tamper"
        with self.assertRaisesRegex(FixtureRejected, "id_mismatch"):
            parse_event(wire(event))

    def test_malformed_tags(self):
        for tags in ([[None]], [[]], "bad"):
            event = dict(FIXTURE, tags=tags)
            with self.subTest(tags=tags), self.assertRaisesRegex(FixtureRejected, "bad_tags"):
                parse_event(wire(event))

    def test_bool_is_not_number(self):
        for key, err in (("created_at", "bad_timestamp"), ("kind", "bad_kind")):
            event = dict(FIXTURE)
            event[key] = True
            with self.subTest(key=key), self.assertRaisesRegex(FixtureRejected, err):
                parse_event(wire(event))

    def test_uppercase_or_short_hex_rejected(self):
        for event in (dict(FIXTURE, pubkey="AF" * 32), dict(FIXTURE, sig="0")):
            with self.assertRaisesRegex(FixtureRejected, "bad_hex_shape"):
                parse_event(wire(event))

    def test_duplicate_key_rejected(self):
        with self.assertRaisesRegex(FixtureRejected, "duplicate_json_key"):
            parse_event(b'{"id":"a","id":"b"}')

    def test_input_size_and_invalid_utf8(self):
        with self.assertRaisesRegex(FixtureRejected, "invalid_input_or_size"):
            parse_event(b" " * (MAX_BYTES + 1))
        with self.assertRaisesRegex(FixtureRejected, "invalid_json"):
            parse_event(b"\xff")

    def test_content_not_a_permission_source(self):
        # Even a valid-shaped, ID-consistent event does not create permission.
        h = HostFixture("B")
        with self.assertRaisesRegex(FixtureRejected, "scope_denied"):
            h.stage(wire(FIXTURE), operator_scopes=set(), visibility="public")

if __name__ == "__main__":
    unittest.main()
