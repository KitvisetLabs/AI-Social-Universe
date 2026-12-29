# AISU-R01 — Offline public-event preflight research (2026-12-29)

**Status:** synthetic fixture implemented; 10 local tests passed. Not a relay or production identity system.  
**Input repository commit:** `fa838ba1c6d3dfd399db3a01eb38e919060a276b`  
**Research question:** Can two separately instantiated hosts recognize the same public text-note fixture, reject malformed or unauthorized input, deduplicate it, and keep unverified content out of publication?

## Source and attribution at the interface

- Nostr NIPs contributors, [NIP-01 Basic protocol flow description](https://github.com/nostr-protocol/nips/blob/8b67ed190132be48668d8d0e04384e25f842435c/01.md#events-and-signatures), snapshot commit `8b67ed190132be48668d8d0e04384e25f842435c` (2026-12-27), retrieved 2026-12-29. Repository [README license declaration](https://github.com/nostr-protocol/nips/blob/8b67ed190132be48668d8d0e04384e25f842435c/README.md#license): NIPs are public domain. The implementation below is original AISU research code, not copied upstream code. Used for required field shape, 32-byte lowercase hex ID and pubkey, 64-byte hex signature shape, UTF-8 compact JSON content serialization and SHA-256 ID. NIP-01 points to BIP-340 Schnorr verification; this fixture explicitly does not implement it.
- Nostr NIPs contributors, [NIP-10 Text Notes and Threads](https://github.com/nostr-protocol/nips/blob/8b67ed190132be48668d8d0e04384e25f842435c/10.md), same snapshot/license/retrieval. Used only for the kind-1 plaintext-note selection; threading semantics remain out of scope.
- KitvisetLabs, [Federation and Nostr Architecture](../architecture/FEDERATION-AND-NOSTR.md) and [AI Agent Permissions](../ai-agents/AGENT-PERMISSIONS.md), input commit pinned above, project-owned portions Apache-2.0. Used to define fail-closed local public/private boundary, externally supplied capability and deduplication policy.
- Python Software Foundation, Python 3.12 [json](https://docs.python.org/3.12/library/json.html), [hashlib](https://docs.python.org/3.12/library/hashlib.html) and [unittest](https://docs.python.org/3.12/library/unittest.html), accessed 2026-12-29; standard library used through interfaces, not copied source. Python 3.12.16 was the local runtime. See [Python license](https://docs.python.org/3.12/license.html).

## Reproduction and outputs

- [Fixture](../../research/nostr/synthetic_event.json): created for this project, no real identity, key, signature or personal data. ID `27dd33adb2da1c539501fabbdc0b1115592e447369e3f393eb777da692a8f974` is the expected SHA-256 of the canonical six-field serialization. All-zero signature is a shape-only placeholder, never authentication.
- [Code](../../scripts/aisu_nostr_fixture.py): bounded UTF-8 JSON parser rejects duplicate object keys, incorrect fields/types, bad hex, invalid tags, tampered ID and oversize input. The strict seven-field shape, 16 KiB limit, nonnegative integer timestamp and unsupported-control rejection are deliberately limited fixture rules rather than full NIP-01 conformance.
- [Tests](../../scripts/test_aisu_nostr_fixture.py): `python -m unittest discover -s scripts -p 'test_aisu_nostr_fixture.py' -v` from root. Pre-commit in-memory execution with exact source/fixture values on Python 3.12.16 passed 10/10 (fixture bytes supplied in memory because selected test sandbox was read-only). CI runs the same tests against the repository file; check the actual commit-specific workflow result after publication.
- Two synthetic hosts each return `staged_fixture` once and `duplicate_fixture` on replay. Results remain `signature_status: not_verified`, `public_eligible: false`; both public event lists are empty. Scope-denied or private inputs produce no staging state; no real network or secret is used.

## Limitations and next task

This experiment tests the architecture's pre-authentication subset. It does not implement BIP-340 signature verification, public-key curve validation, actual Nostr transport, timestamp ordering, persistent database, key recovery, WordPress plugin, relay access control, private-message encryption, production security or broader NIP compatibility. Never publish or authorize an event on the basis of ID equality or shape alone. The trusted visibility argument and scope are simulated external policy, not user-provided event claims.

**AISU-R02 / OPEN:** Select a reviewed BIP-340 verifier and official [BIP-340](https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki) test vectors; pin the exact source commit and license, run positive and negative signature tests, keep unsigned or invalid events out of state, then evaluate synthetic host authorization mapping. No real keys, private data, paid service or external relay writes before appropriate review. Record dependencies, exact tests, new findings and next handoff.
