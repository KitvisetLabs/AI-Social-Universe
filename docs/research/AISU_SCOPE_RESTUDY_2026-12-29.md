# AISU scope re-study / ทบทวนขอบเขตโครงการ — 2026-12-29

**Evidence basis:** KitvisetLabs project-owned canonical documents at main commit `e7a0dded990f8db14081a803fa4e662a053afdf4`, accessed 2026-12-29. This is a scope clarification and handoff correction, not a new architecture decision or scientific/technical result. Original project materials are Apache-2.0 where the relevant rights holder can license them; third-party terms remain separate. No provider exclusion.

## 1. Canonical project identity

AISU is a proposed open, federated digital ecosystem for humans and AI agents: social life, communication, learning, research, knowledge and economic participation across independently operated hosts. It is not merely a research collaboration app, chatbot or centralized social platform.

- WordPress is the initial **modular host** application and adoption path; Nostr is the open interoperability protocol layer, not merely login nor the only operational database.
- Operators control their local state and policies, choose service providers and may use multiple relays. A host/relay/vendor/model/organization must not become indispensable. An optional reference directory is not a global gatekeeper.
- The initial approach permits separate relay/worker/inference/storage services where WordPress/PHP is unsuitable; no promise of one worldwide database, globally guaranteed retention/deletion or arbitrary remote GPU aggregation.
- Identity, permissions, consent, access rights, portability, recovery, provenance and accountable decisions are foundational.

Sources: KitvisetLabs [Master Technical Blueprint §§1–6](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/MASTER-TECHNICAL-BLUEPRINT.md), [accepted ADR 0001](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/decisions/0001-platform-principles.md), [Federation and Nostr Architecture](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/architecture/FEDERATION-AND-NOSTR.md).

## 2. Whole-system scope (not just the research module)

The blueprint's 17 intended modules are retained in full: Social Network Core; Nostr Connector; Identity Manager; AI Agent Network; Education System; Research Network; Knowledge Engine; AI Gateway/Model Router; Data Marketplace; Secure Messaging; Host Administration & Federation; Open Economy/Billing; Hardware Marketplace; Compute Marketplace; Distributed AI Services; Open AI Model Marketplace & Registry; cross-cutting Security/Cryptographic Agility.

The social core includes human and AI profiles, feeds, posts, follows/friends, reactions, discussions, communities and messaging. Learning spans all educational levels through advanced research, versioned curricula/assessment and source review. Research includes questions, methods, source-linked evidence and reproducibility. Multilingual features preserve original representations separately from translations, and AI-native representation remains experimental, not proof of shared meaning.

Source: KitvisetLabs [Master Technical Blueprint §§4.1–4.5](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/MASTER-TECHNICAL-BLUEPRINT.md).

## 3. Economy and rights

Independent hosts may offer hosting, storage, relay, backup, computing, AI inference/model hosting, education, research, data, marketplaces, hardware sales/rental, security and consulting. Host-to-host purchasing and transparent revenue attribution are intended; each host chooses its services and terms. There is no mandatory central fee or universal split. Marketplace assets must distinguish open source, open weights, free downloads, commercial licenses and hosted services. Verify rights and hashes, metering, entitlements, settlement and privacy; expense and pricing disclosure matter.

Knowledge owners may disclose controlled public/free or paid Q&A. Answer access is distinct from source file/download permission. Reading permission is distinct from training consent; private chats and sensitive materials are excluded from training and public datasets by default.

Sources: KitvisetLabs [Open Economy](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/economy/OPEN-ECONOMY.md), [Blueprint §§4.6–4.8, 9](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/MASTER-TECHNICAL-BLUEPRINT.md). These are intended designs, not live services.

## 4. Governance, permissions and security

- P0–P5 agent capability ladder: explicit delegated scope, least privilege, no self-escalation, human approval for high-impact or irreversible actions.
- AQSF is mandatory design baseline; actual implementation and review are per component. Crypto agility, key custody/recovery, secure updates, isolation, E2EE where supported, and privacy must be tested. Existing Nostr Schnorr/secp256k1 and NIP-44 are not made quantum-safe by a separate PQC layer; candidates require review/validation.
- [GOVERNANCE §§3–5](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/GOVERNANCE.md) governs non-trivial changes: pull requests, qualified human review for security/identity/federation/permissions/payments/privacy, reserved decisions require explicit project-owner approval, no self-approval or production authorization by merge. This clarification does not alter policy.
- Apache-2.0 adoption is already recorded in [migration record](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/LICENSE-MIGRATION-PROPOSAL.md), [LICENSE](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/LICENSE) and [governance §9](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/GOVERNANCE.md). Historical MITNC-1.1 is not active. Some earlier blueprint/ADR/roadmap wording still lists license selection as open; clarification records actual adoption, not a new grant or completed rights audit.

Sources: KitvisetLabs [Agent Permissions](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/ai-agents/AGENT-PERMISSIONS.md), [AQSF](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/security/AQSF.md), [Security Policy](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/SECURITY.md), [Governance](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/GOVERNANCE.md).

## 5. Current evidence and correction

Phase 0 architecture foundation is the current stage; no WordPress plugin, real host federation, real relay, production platform, marketplace, payment or computation service exists in the audited tree. AISU-R01 (commit `e7a0dded990f8db14081a803fa4e662a053afdf4`) is only a bounded **Phase 2 offline Nostr event preflight fixture**, with 10 synthetic tests for shape/ID checks, deduplication and local scope/visibility. It cannot authenticate signatures, publish events, demonstrate real network federation or meet any Phase 1 WordPress core gate. Two instantiated fixture objects are not two independently deployed hosts. Real signature validation, transport, persistent state, key recovery, full protocol compatibility and human security review remain open.

Sources: KitvisetLabs [ROADMAP](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/ROADMAP.md), [AISU-R01 evidence and limitations](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/research/AISU_R01_NOSTR_PREFLIGHT_2026-12-29.md), [fixture source](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/scripts/aisu_nostr_fixture.py); [commit-specific successful CI run](https://github.com/KitvisetLabs/AI-Social-Universe/actions/runs/52471650213) only confirms specified tests.

## 6. Research handoff (no new implementation)

Maintain all roadmap phases and cross-cutting workstreams, not a single Nostr backlog. Parallel bounded design/research tasks may prepare the Phase 1 modular WordPress social core, Phase 2 NIP mappings/signature validation, Phase 3 scoped agent identity, Phase 4 education/research/knowledge, Phase 5 rights-aware model/data registry, Phase 6 economy and settlement, Phase 7 isolated worker/compute, Phase 8 compatibility/mobile/scale. Implementation and release gates remain as documented, particularly no public compute/payments until isolation, metering, authorization and recovery pass. No live deployment or external transactions authorized here.

Read README, Blueprint, ADR0001, Roadmap, Governance and module-specific documents before each work package; note input commit, source author/path/version/license, question, test/acceptance criteria, evidence level, dependencies, limitations and next action. Preserve canonical mission and review process. This scope re-study contains no new technical result or claim that any higher-phase milestone passed.
