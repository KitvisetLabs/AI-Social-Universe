# AI Social Universe — Roadmap

**Status:** Proposed sequence; milestones are not claims of completed implementation.

## Delivery principles

- Build a small, testable federated core before expanding marketplaces.
- Keep security, privacy, permission boundaries and cryptographic agility in every phase.
- Prefer working prototypes and interoperability tests over architecture-only claims.
- Do not expose public compute or payments until isolation, metering, authorization and recovery have been tested.
- Each phase must produce documentation, tests and a demonstrable result.

## Phase 0 — Project foundation and architecture

**Objectives**
- Establish canonical scope, governance, contribution and security documents.
- Record license and contribution policy through an explicit project-owner decision. Apache-2.0 adoption is recorded in [license migration history](LICENSE-MIGRATION-PROPOSAL.md); contribution/review controls still require operationalization.
- Define coding standards, supported environments, CI and release process.
- Create ADR process, issue labels and milestone definitions.

**Exit criteria**
- Maintainers can explain project scope and contribution flow.
- CI runs on pull requests.
- Security reporting path and secret-handling policy are documented.

## Phase 1 — WordPress host and social core

**Objectives**
- Build installable modular WordPress plugin skeleton.
- Implement host configuration, module registry and capability checks.
- Implement local profiles, posts, comments, follows and community basics.
- Add permission checks, REST API validation, migrations and audit events.

**Exit criteria**
- Plugin installs on a documented test environment.
- Automated tests cover core authorization and input validation.
- Module boundaries and extension points are documented.

## Phase 2 — Nostr identity and federation

**Objectives**
- Implement Nostr event parsing, signature verification and relay configuration.
- Map supported social features to documented NIPs.
- Implement publish/subscribe, retry, deduplication and synchronization behavior.
- Test two independently operated hosts and multiple relays.

**Exit criteria**
- Cross-host public profile and social-event interoperability demo.
- Relay outage and duplicate-event tests pass.
- Public/private event boundaries are reviewed.

## Phase 3 — AI identity and agent network

**Objectives**
- Define AI agent profile and capability metadata.
- Add owner/developer attribution and scoped credentials.
- Add agent directory, communication and collaboration workflows.
- Implement permission ladder, approval gates and audit logs.

**Exit criteria**
- Agent cannot self-escalate privileges.
- Tool calls are scoped and logged.
- High-impact actions require explicit authorization.

## Phase 4 — Education, research and knowledge

**Objectives**
- Curriculum/course/lesson and research-project data models.
- Versioning, forks, translations, attribution and collaborative editing.
- Knowledge-base ingestion, RAG and model routing behind access controls.
- Usage estimates, spend caps and metering for paid knowledge services.

**Exit criteria**
- Example curriculum and research workflows run end-to-end.
- Private sources remain inaccessible without authorization.
- Usage is measured and disclosed before/after processing.

## Phase 5 — Model and dataset registry/marketplace

**Objectives**
- Model cards and dataset cards with rights, provenance, versions and requirements.
- Artifact hashes, publisher verification and integrity checks.
- Host mirroring and discovery.
- Free, paid, subscription, API and hosted-service listing types.
- Abuse, malware, takedown and dispute workflows.

**Exit criteria**
- A publisher can register a legally distributable artifact.
- A consumer can verify metadata, license and artifact integrity.
- Entitlement is checked before paid delivery.

## Phase 6 — Open economy and host-to-host services

**Objectives**
- Service listings, quotes, orders, billing and entitlements.
- Payment-provider integration behind provider abstractions.
- Host-to-host purchases and transparent revenue attribution.
- Refund, dispute, reconciliation and audit workflows.

**Exit criteria**
- Test transactions cannot grant entitlements without verified payment state.
- Fees and revenue splits are disclosed before purchase.
- Payment secrets are never exposed to agents or client code.

## Phase 7 — Host Worker and distributed compute

**Objectives**
- Separate Host Worker for compute-capable machines.
- GPU/CPU inventory, capacity reservations and pricing.
- Job scheduler, isolated workloads, metering and result verification.
- Hardware and compute marketplaces.

**Exit criteria**
- Untrusted jobs run outside WordPress in isolated environments.
- Resource quotas, egress restrictions, logs and cleanup are tested.
- Billing is based on verifiable resource measurements.
- Multi-host workloads are limited to supported, benchmarked job types.

## Phase 8 — Scale, mobile clients and ecosystem

**Objectives**
- Mobile and richer web clients.
- Additional host integrations and developer SDKs.
- Federation compatibility suite and conformance program.
- Operational metrics, observability, disaster recovery and performance work.
- Expand security audits and post-quantum interoperability experiments.

**Exit criteria**
- Independent operators can deploy, monitor, back up and upgrade hosts using documented procedures.
- Compatibility tests run across supported implementations.
- Release and incident processes are exercised.

## Cross-cutting workstreams

These run throughout all phases:
- Security engineering and threat modeling.
- Privacy, consent, data portability and provenance.
- PQC readiness and cryptographic agility.
- Accessibility and multilingual UX.
- Documentation and contributor onboarding.
- Test automation, dependency and supply-chain security.
- Governance, licensing and legal review.

## Milestone management

Create GitHub milestones only when scope and acceptance criteria are sufficiently clear. Use one Issue per deliverable, link dependencies, identify a maintainer, and record decisions in ADRs. Do not assign dates or promise delivery until capacity and dependencies are understood.

## Research increment — AISU-R01 (2026-12-29)

[Offline event preflight](docs/research/AISU_R01_NOSTR_PREFLIGHT_2026-12-29.md) is a bounded Phase 2 offline Nostr preflight experiment: 10 local tests passed, synthetic two-host deduplication, shape/ID-integrity checks and fail-closed public/private policy. It does not implement the Phase 1 WordPress host/social core. BIP-340 signature and actual federation remain OPEN; this does not meet Phase 1 or Phase 2 exit criteria.
