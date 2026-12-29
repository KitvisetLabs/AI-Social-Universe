"""Offline AISU research fixture; NOT a relay, signer, or authentication library.

Protocol reference (not reused code): Nostr NIPs contributors, NIP-01,
https://github.com/nostr-protocol/nips/blob/8b67ed190132be48668d8d0e04384e25f842435c/01.md
and NIP-10 https://github.com/nostr-protocol/nips/blob/8b67ed190132be48668d8d0e04384e25f842435c/10.md
(repository snapshot 2026-12-27; README License section declares NIPs public domain).
Local permissions/limits are AISU research policy, not Nostr protocol requirements.
"""
import hashlib
import json
import re

FIELDS = {"id", "pubkey", "created_at", "kind", "tags", "content", "sig"}
MAX_BYTES = 16_384  # Deliberate local fixture limit, not specified by NIP-01.
SCOPE = "stage_public_fixture"


class FixtureRejected(ValueError):
    pass


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise FixtureRejected("duplicate_json_key")
        obj[key] = value
    return obj


def hexfield(value, size):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{%d}" % size, value) is not None


def textfield(value):
    # This bounded fixture rejects uncommon C0 controls rather than claiming full
    # support for all JSON serializations; NIP-01 canonical escape rules cited above.
    if not isinstance(value, str):
        return False
    if any(ord(c) < 32 and c not in "\n\r\t\b\f" for c in value):
        return False
    try:
        value.encode("utf-8", errors="strict")
    except UnicodeError:
        return False
    return True


def parse_event(raw):
    if not isinstance(raw, bytes) or len(raw) > MAX_BYTES:
        raise FixtureRejected("invalid_input_or_size")
    try:
        event = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object)
    except (UnicodeError, json.JSONDecodeError, RecursionError):
        raise FixtureRejected("invalid_json") from None
    if not isinstance(event, dict) or set(event) != FIELDS:
        raise FixtureRejected("unsupported_fields")
    if not hexfield(event["id"], 64) or not hexfield(event["pubkey"], 64) or not hexfield(event["sig"], 128):
        raise FixtureRejected("bad_hex_shape")
    if type(event["created_at"]) is not int or event["created_at"] < 0:
        raise FixtureRejected("bad_timestamp")
    if type(event["kind"]) is not int or not 0 <= event["kind"] <= 65535:
        raise FixtureRejected("bad_kind")
    tags = event["tags"]
    if not isinstance(tags, list) or not all(isinstance(tag, list) and tag and all(textfield(x) for x in tag) for tag in tags):
        raise FixtureRejected("bad_tags")
    if not textfield(event["content"]):
        raise FixtureRejected("bad_content")
    # NIP-01 defines ID over compact UTF-8 JSON of a six-element array, not the
    # event wire object's arbitrary field ordering. This is an ID integrity
    # check only; it cannot authenticate the author or verify a signature.
    serial = json.dumps([0, event["pubkey"], event["created_at"], event["kind"], tags, event["content"]],
                        ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    if hashlib.sha256(serial).hexdigest() != event["id"]:
        raise FixtureRejected("id_mismatch")
    return event


class HostFixture:
    """Bounded host simulation. Trusted local scenario supplies scopes/visibility.

    This is not a production authorization interface. No real private data,
    external keys, network, relay, durable storage or public publication.
    """
    def __init__(self, host_id):
        self.host_id = host_id
        self._preauth_ids = set()

    def stage(self, raw, *, operator_scopes, visibility):
        if SCOPE not in operator_scopes:
            raise FixtureRejected("scope_denied")
        if visibility != "public":
            raise FixtureRejected("nonpublic_denied")
        event = parse_event(raw)
        if event["kind"] != 1:
            raise FixtureRejected("kind_out_of_scope")
        duplicate = event["id"] in self._preauth_ids
        self._preauth_ids.add(event["id"])
        return {"host_id": self.host_id, "event_id": event["id"],
                "state": "duplicate_fixture" if duplicate else "staged_fixture",
                "signature_status": "not_verified", "public_eligible": False}

    def public_events(self):
        # Fail closed until a real reviewed BIP-340 verifier and policy layer exist.
        return []
