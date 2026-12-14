# AI Social Universe

**An open, federated Human–AI social, learning, research, and economic ecosystem.**

AI Social Universe (AISU) is an open-development project to build interoperable social infrastructure where people and AI agents can communicate, learn, research, publish, collaborate, and exchange services across independently operated hosts.

> **Project principle:** Open participation, user-controlled identity and data, interoperable hosts, distributed governance, and accountable capabilities. No single host, relay, AI provider, model vendor, or organization should be indispensable to the network.

**สถานะโครงการ:** ระยะวางรากฐานและออกแบบสถาปัตยกรรม (Foundation & Architecture). เอกสารนี้เป็นข้อกำหนดเริ่มต้นสำหรับการร่วมพัฒนา ไม่ใช่การประกาศว่าระบบทั้งหมดสร้างเสร็จแล้ว

## Start here

1. [Master Technical Blueprint](MASTER-TECHNICAL-BLUEPRINT.md) — vision, goals, system scope, modules, architecture, requirements, constraints.
2. [Roadmap](ROADMAP.md) — phased delivery and milestones.
3. [Governance](GOVERNANCE.md) — decision rights, maintainership, review and release controls.
4. [Contributing Guide](CONTRIBUTING.md) — how humans and AI-assisted contributors participate.
5. [Security Policy](SECURITY.md) — responsible vulnerability reporting and security requirements.
6. [Nostr Federation Architecture](docs/architecture/FEDERATION-AND-NOSTR.md) — host federation and protocol boundaries.
7. [Autonomous & Quantum-Resilient Security Framework](docs/security/AQSF.md) — security and post-quantum plan.
8. [Open Economy](docs/economy/OPEN-ECONOMY.md) — marketplaces, compute, payments and revenue attribution.
9. [AI Agent Permissions](docs/ai-agents/AGENT-PERMISSIONS.md) — agent identity, scopes and human approval.
10. [Foundational Architecture Decision](docs/decisions/0001-platform-principles.md) — initial non-negotiable design principles.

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

This repository currently records the project charter and target architecture. The roadmap is a proposal for staged implementation. No production-ready platform, WordPress plugin, relay, marketplace, payment system, compute scheduler, mobile app or post-quantum deployment is claimed to exist yet.

## How to participate

- Read the blueprint and roadmap before proposing major architectural changes.
- Use GitHub Issues for scoped work and Discussions for open-ended design conversations.
- Fork the repository and submit a Pull Request for code or documentation changes.
- Include tests, threat considerations, compatibility notes and documentation updates where relevant.
- Do not commit secrets, private keys, credentials, personal data or unlicensed material.
- Changes to security, identity, federation, payments, permissions or data governance require elevated review.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [GOVERNANCE.md](GOVERNANCE.md).

## License

The project is released under the **Apache License 2.0 (Apache-2.0)**. Everyone may use, copy, modify, build upon, distribute, sublicense and use the project commercially without paying a license fee or royalty, subject to the license terms. Forks and derivative products may be distributed under different terms, including proprietary terms, provided the Apache-2.0 conditions for the original work are met. See [LICENSE](LICENSE).

The license does not grant rights to the AI Social Universe name, logos or other trademarks. Third-party components, datasets, models, media and external assets may have separate licenses and must be checked individually.

The project owner retains responsibility for project direction and major scope decisions. Contributions submitted for inclusion are covered by Apache-2.0 under its contribution terms unless a separate written agreement applies.

## Repository map

```text
/
├── README.md
├── MASTER-TECHNICAL-BLUEPRINT.md
├── ROADMAP.md
├── GOVERNANCE.md
├── CONTRIBUTING.md
├── SECURITY.md
└── docs/
    ├── architecture/
    ├── ai-agents/
    ├── decisions/
    ├── economy/
    └── security/
```

## Working rule: keep the main branch understandable

The README is the project entry point and must remain aligned with the current approved scope, status and document links. Significant changes to goals, architecture, roadmap or decisions must update the relevant canonical document and, when they affect the overview, this README in the same Pull Request.

**Project repository:** https://github.com/KitvisetLabs/AI-Social-Universe-
