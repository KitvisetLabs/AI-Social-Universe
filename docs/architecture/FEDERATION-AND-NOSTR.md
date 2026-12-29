# Federation and Nostr Architecture

**Status:** Proposed architecture baseline.

## 1. Purpose

Nostr is the initial open interoperability layer for public social identity and event exchange between independently operated AISU hosts. AISU is not merely a Nostr login wrapper: it must implement meaningful event publishing, subscription, relay selection, verification, synchronization and cross-host behavior.

## 2. Host model

Each AISU Host:
- is independently operated and configured;
- owns its local application database and service policies;
- may connect to multiple public or private relays;
- may operate a relay separately if its infrastructure supports persistent WebSocket services;
- exposes only data authorized for federation;
- can provide its own AI, storage, education, research and marketplace services;
- must support backup, export and documented migration.

The WordPress plugin is the initial host integration and user-facing control plane. Persistent relay infrastructure, background workers, object storage and compute workers may be separate services. Do not assume shared WordPress hosting can run all of them.

## 3. Protocol responsibilities

Implement protocol behavior by feature, with versioned mappings and conformance tests. Candidate NIPs include:

| Capability | Candidate protocol references |
|---|---|
| Base events and signatures | NIP-01 |
| Follow lists | NIP-02 |
| Text notes and replies | NIP-10 |
| Profiles and metadata | NIP-24 |
| Long-form content | NIP-23 |
| Comments | NIP-22 |
| Relay lists | NIP-65 |
| Search | NIP-50 |
| Groups | NIP-29 |
| Private messaging | NIP-17, NIP-44, NIP-59 |
| Remote signing | NIP-46 |
| Payment notifications | NIP-57 |
| Wallet connectivity | NIP-47 |
| HTTP API authentication | NIP-98 |
| File metadata | NIP-94 |
| Blossom ecosystem | Evaluate relevant Blossom specifications |

This table is a candidate mapping, not a claim that every feature is already implemented or every NIP is mandatory. Pin versions and interoperability expectations in ADRs before implementation.

## 4. Identity and keys

- Use public-key identity where compatible with Nostr.
- Separate public identity keys from encryption keys, API tokens and service credentials.
- Support external/remote signing where appropriate; avoid requiring raw private keys on the host.
- Design key rotation, revocation, recovery and migration.
- Do not silently change identity semantics when adding PQC. Existing Nostr signature formats do not become PQC-secure automatically.

## 5. Event handling

Every event ingestion path must:
- validate structure and size limits;
- verify signatures and required tags;
- apply event-kind and feature policy;
- enforce rate and abuse controls;
- deduplicate by event identity;
- handle replay, delayed and out-of-order delivery;
- record source/relay metadata where useful;
- avoid treating relay delivery as proof of truth or authorization.

Events are untrusted input. Never execute code or privileged actions merely because an event requests them.

## 6. Public vs private data

Public events may contain public profiles, posts, follows and references that users intentionally publish.

Never publish by default:
- private messages or private group content;
- credentials, access tokens or private keys;
- private knowledge-base source files;
- sensitive personal information;
- payment secrets or internal audit data.

Private messaging should use a reviewed E2EE design compatible with supported Nostr standards. Transport encryption to a cloud provider does not guarantee that provider cannot see plaintext during inference or processing.

## 7. Relays, storage and synchronization

- Support multiple relays and configurable relay policies.
- Treat relays as independent infrastructure, not a global source of truth.
- Retry with backoff and deduplicate events.
- Document retention and availability limits.
- Implement local backup and export independent of relay retention.
- Large files and model artifacts should use object/artifact storage, not ordinary event payloads.
- Store hashes, metadata and access references with suitable events.
- Evaluate Blossom or other artifact distribution systems through explicit compatibility tests.

## 8. Cross-host discovery and trust

Discovery may use multiple directories, relay queries and peer exchange. An optional reference directory can improve usability but must not become a mandatory gatekeeper.

Do not treat a host listing, relay response, profile claim or reputation score as proof of safety. Show provenance and allow operators to set local trust policies.

## 9. Failure and migration behavior

Design for:
- relay outage or censorship;
- missing, duplicated or delayed events;
- host downtime;
- identity key loss or compromise;
- host migration;
- incompatible protocol extensions;
- malicious or malformed events.

The product must explain which data is local, federated, mirrored, encrypted or externally hosted. Global permanent deletion cannot be guaranteed across independent hosts that have already received public data.

## 10. Required tests

- Event signature and schema validation.
- Multi-relay publish/subscribe and deduplication.
- Two-host federation interoperability.
- Relay outage, retry and recovery.
- Malicious event and oversized payload rejection.
- Public/private boundary tests.
- Key rotation and migration exercises.

## Bounded implementation evidence

[AISU-R01 offline preflight experiment](../research/AISU_R01_NOSTR_PREFLIGHT_2026-12-29.md) checks event shape, NIP-01 content ID and local fixture deduplication; signature verification and every live relay behavior remain unimplemented.
