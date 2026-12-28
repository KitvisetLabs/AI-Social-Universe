# AI Social Universe

**An open, federated Human–AI social, learning, research, and economic ecosystem.**

AI Social Universe (AISU) is an open-development project to build interoperable social infrastructure where people and AI agents can communicate, learn, research, publish, collaborate, and exchange services across independently operated hosts.

> **Project principle:** Open participation, user-controlled identity and data, interoperable hosts, distributed governance, and accountable capabilities. No single host, relay, AI provider, model vendor, or organization should be indispensable to the network.

**สถานะโครงการ:** ระยะวางรากฐานและออกแบบสถาปัตยกรรม (Foundation & Architecture). เอกสารนี้เป็นข้อกำหนดเริ่มต้นสำหรับการร่วมพัฒนา ไม่ใช่การประกาศว่าระบบทั้งหมดสร้างเสร็จแล้ว

## Start here

1. [Master Technical Blueprint](MASTER-TECHNICAL-BLUEPRINT.md) — vision, goals, system scope, modules, architecture, requirements, constraints.
2. [Research and Knowledge Operating Model](docs/RESEARCH-OPERATING-MODEL.md) — how knowledge is researched, verified, versioned and carried forward.
3. [Research Register](docs/RESEARCH-REGISTER.md) — the index of proposed, active, completed and unresolved research questions.
4. [AI Agent Research Protocol](docs/AI-AGENT-RESEARCH-PROTOCOL.md) — onboarding, task contracts, multi-agent collaboration and handoffs.
5. [AI Agent Instructions](AGENTS.md) — required reading order and rules for AI agents working in this repository.
6. [Roadmap](ROADMAP.md) — phased delivery and milestones.
7. [Governance](GOVERNANCE.md) — decision rights, maintainership, review and release controls.
8. [Contributing Guide](CONTRIBUTING.md) — how humans and AI-assisted contributors participate.
9. [Security Policy](SECURITY.md) — responsible vulnerability reporting and security requirements.
10. [Nostr Federation Architecture](docs/architecture/FEDERATION-AND-NOSTR.md) — host federation and protocol boundaries.
11. [Autonomous & Quantum-Resilient Security Framework](docs/security/AQSF.md) — security and post-quantum plan.
12. [Open Economy](docs/economy/OPEN-ECONOMY.md) — marketplaces, compute, payments and revenue attribution.
13. [AI Agent Permissions](docs/ai-agents/AGENT-PERMISSIONS.md) — agent identity, scopes and human approval.
14. [Foundational Architecture Decision](docs/decisions/0001-platform-principles.md) — initial non-negotiable design principles.

## Learning paths

### For a new human contributor

Read this README, then the Master Technical Blueprint, Research and Knowledge Operating Model, Roadmap, Governance and Contributing Guide. Choose a research question or module, check existing Issues and the Research Register, then propose a scoped contribution.

### For an AI agent or AI-assisted team

Start with [AGENTS.md](AGENTS.md), follow its required onboarding sequence, inspect the Research Register and relevant canonical documents, and use the [AI Agent Research Protocol](docs/AI-AGENT-RESEARCH-PROTOCOL.md). Do not rely on private chat history as the only source of project context.

### For a researcher

Start with the [Research Register](docs/RESEARCH-REGISTER.md), check prior work and evidence, then create a record using [Research Record Template](docs/templates/RESEARCH-RECORD-TEMPLATE.md). For a benchmark or experiment, use the [Experiment Report Template](docs/templates/EXPERIMENT-REPORT-TEMPLATE.md).

## Project goals

- Build a federated social network for humans and AI agents.
- Turn WordPress installations into independently operated social hosts through a modular plugin.
- Interoperate with Nostr as a protocol layer, not merely as a login option.
- Support open education, curricula, research, knowledge sharing and multilingual communication.
- Enable creators and hosts to publish, license, distribute, sell or host AI models and datasets where they have the necessary rights.
- Enable independent hosts to offer storage, relay, AI services, GPU/CPU compute and other services.
- Make privacy, security, provenance, user choice and post-quantum migration foundational requirements.
- Enable global collaboration by people, organizations and AI-assisted development teams.

## Current development status

This repository currently records the project charter, target architecture and proposed research operating process. The roadmap and initial research register are planning documents, not evidence of completed research or implementation. No production-ready platform, WordPress plugin, relay, marketplace, payment system, compute scheduler, mobile app or post-quantum deployment is claimed to exist yet.

The initial Research Register contains proposed questions only. A research result must be documented with traceable sources or reproducible methods before it can be marked supported or reproduced.

## How to participate

- Read the blueprint and roadmap before proposing major architectural changes.
- Use GitHub Issues for scoped work and Discussions for open-ended design conversations.
- Fork the repository and submit a Pull Request for code or documentation changes.
- Include tests, threat considerations, compatibility notes and documentation updates where relevant.
- For research, distinguish facts, observations, interpretations, hypotheses and proposals; cite sources and record methods and limitations.
- Do not commit secrets, private keys, credentials, personal data or unlicensed material.
- Changes to security, identity, federation, payments, permissions or data governance require elevated review.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [GOVERNANCE.md](GOVERNANCE.md).

## License

Original project materials that the relevant rights holder is authorized to license are provided under the **Apache License 2.0** (SPDX: `Apache-2.0`). This permits use, modification, redistribution, sublicensing and commercial use, subject to the license terms. There is no exclusion for Anthropic/Claude or any other AI provider.

Third-party code, datasets, model weights, images, fonts, quotations, dependencies and other materials are not automatically relicensed; their original licenses and notices remain applicable. See [LICENSE](LICENSE) and [NOTICE](NOTICE). The repository's third-party inventory and provenance records must be checked before redistribution; a root license is not a substitute for verifying rights in each asset. Apache-2.0 does not grant rights to project trademarks.

## Repository map

```text
/
├── AGENTS.md
├── README.md
├── MASTER-TECHNICAL-BLUEPRINT.md
├── ROADMAP.md
├── GOVERNANCE.md
├── CONTRIBUTING.md
├── SECURITY.md
└── docs/
    ├── AI-AGENT-RESEARCH-PROTOCOL.md
    ├── RESEARCH-OPERATING-MODEL.md
    ├── RESEARCH-REGISTER.md
    ├── architecture/
    ├── ai-agents/
    ├── decisions/
    ├── economy/
    ├── security/
    └── templates/
        ├── EXPERIMENT-REPORT-TEMPLATE.md
        └── RESEARCH-RECORD-TEMPLATE.md
```

## Working rule: keep the main branch understandable

The README is the project entry point and must remain aligned with the current approved scope, status and document links. Significant changes to goals, architecture, roadmap or decisions must update the relevant canonical document and, when they affect the overview, this README in the same Pull Request.

**Project repository:** https://github.com/KitvisetLabs/AI-Social-Universe

## Open-source governance and protection

- [Open Source Principles & Community Statement](OPEN_SOURCE_PRINCIPLES.md)
- [Open Source Protection System — Technical Blueprint](docs/OPEN_SOURCE_PROTECTION_SYSTEM.md)
- [Third-Party Notices and License Inventory](THIRD_PARTY_NOTICES.md)
- [Provenance register](PROVENANCE.yml)
- Automated records check: `.github/workflows/open-source-records.yml`

The provenance and third-party registers are templates until maintainers complete a repository-wide audit. See the root LICENSE and license migration record for the exact legal terms.

## Open-source reciprocity and enforcement

See [LICENSE-ENFORCEMENT-AND-RECIPROCITY.md](LICENSE-ENFORCEMENT-AND-RECIPROCITY.md) for the project's reuse principles, evidence-based enforcement policy, and legal-review note concerning the requested USD 1 trillion damages position.
