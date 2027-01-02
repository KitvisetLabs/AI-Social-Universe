# Governance and Decision-Making

> **หลักสำคัญด้านบารมีและการไม่เบียดเบียน** เมื่อผู้ใช้วิจารณ์ผู้ดูแล ใครรับอุทธรณ์โดยไม่ให้ผู้ถูกวิจารณ์ตัดสินเรื่องของตนเอง [ดูแนวปฏิบัติและบันทึกประกอบงานวิจัย](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/53f7a63ba3a7b065cfa9017e0c57cc48a56bb433/research/integration/PARAMI_ALL16_RESEARCH_PRACTICE_2027-01-02.md)


## 1. Purpose

This document defines how AI Social Universe is maintained while remaining open to contributions from independent developers, organizations and AI-assisted teams.

## 2. Roles

- **Project Owner:** sets mission, approves material scope and governance changes, and appoints or removes core maintainers.
- **Core Maintainers:** review contributions, maintain modules, protect release quality and coordinate cross-module compatibility.
- **Module Maintainers:** own technical review for designated modules and document module-specific decisions.
- **Contributors:** submit issues, documentation, tests, designs and code through the public contribution process.
- **AI-assisted Contributors/Agents:** may draft, analyze, test and submit work under the same review requirements as other contributors. An AI agent is not automatically a maintainer or trusted authority.
- **Operators/Users:** run hosts, report issues and provide feedback; operating a host does not grant control over the whole federation.

## 3. Decision categories

### Routine decisions
Examples: typo fixes, isolated tests, non-breaking refactors and implementation details within an approved design. Module maintainers may approve these under repository rules.

### Cross-module decisions
Examples: API schemas, identity metadata, event mappings, data models and shared SDK behavior. Require review from affected maintainers and compatibility documentation.

### Reserved decisions
Require explicit Project Owner approval:
- changes to mission, core principles or project-wide scope;
- changes to identity, federation or governance model;
- changes to privacy defaults, data rights or AI-training policy;
- changes to security baseline, cryptographic strategy or agent permission boundaries;
- payment custody, escrow, global fee or revenue policy;
- repository licensing, trademark policy or contribution-rights changes;
- production release or deployment authority changes.

A Pull Request is not approved merely because an AI agent recommends it.

## 4. Contribution and review rules

- All non-trivial changes use Pull Requests.
- Protect the default branch where repository settings permit.
- Require CI checks and at least one qualified human review for code affecting security, identity, payments, federation, privacy or permissions.
- Require additional cross-module review for shared interfaces.
- Keep changes focused and explain risks, migration, tests and documentation impact.
- No self-approval for protected changes.
- Do not commit secrets, personal data, private keys or credentials.
- Use a coordinated disclosure process for vulnerabilities; do not publish exploit details in public Issues before remediation.

## 5. Branch and release model

- `main` is the reviewed integration branch and must remain understandable.
- Contributors should work in feature branches or forks.
- Use semantic versioning for released components where appropriate.
- Releases must include notes, compatibility information and known limitations.
- Production deployment is a separate controlled operation; a merged PR does not itself authorize deployment.

## 6. Transparency and records

- Record architectural decisions in `docs/decisions/`.
- Record meaningful changes in PR descriptions and release notes.
- Update the canonical blueprint, roadmap and README when approved changes affect them.
- Keep decision rationale, alternatives and consequences visible.
- Never present a proposal as an approved implementation.

## 7. Conflict resolution

1. Discuss technical evidence and user impact in the relevant Issue or PR.
2. Ask affected module maintainers for a reasoned recommendation.
3. Escalate cross-module or unresolved project-wide questions to the Project Owner.
4. Record the outcome and rationale.
5. Preserve minority technical concerns where they remain relevant.

## 8. Independence of federated hosts

Repository governance controls this codebase and its official releases only. It does not grant this project authority over independently operated hosts, relays, users or agents. Each operator remains responsible for local policies and legal obligations, subject to protocol interoperability and applicable law.

## 9. License and legal status

The repository is licensed under the **Apache License 2.0 (Apache-2.0)**. Anyone may use, modify, fork, build upon, distribute, sublicense and commercially exploit the licensed project without paying a license fee or royalty, subject to Apache-2.0 conditions. Recipients may apply different terms to their own modifications or derivative works as permitted by Section 4, while preserving required notices and the license for the original work.

This permission does not transfer ownership of contributors' copyrights, grant rights to project trademarks or logos, or override third-party licenses. External libraries, datasets, model weights, media and other assets must retain and comply with their own license terms. Contributions intentionally submitted for inclusion are licensed under Apache-2.0 under Section 5 unless a separate written agreement applies.
