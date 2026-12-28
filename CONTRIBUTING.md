# Contributing to AI Social Universe

Thank you for helping build an open, federated Human–AI ecosystem.

## Before contributing

1. Read [README.md](README.md), [Master Technical Blueprint](MASTER-TECHNICAL-BLUEPRINT.md), [Research and Knowledge Operating Model](docs/RESEARCH-OPERATING-MODEL.md), [Roadmap](ROADMAP.md) and [Governance](GOVERNANCE.md).
2. Search existing Issues, Pull Requests and the [Research Register](docs/RESEARCH-REGISTER.md) to avoid duplicate work.
3. For broad proposals, open a Discussion or Issue before implementation.
4. The repository is licensed under [Apache License 2.0](LICENSE). You may use, modify, fork, distribute and commercially exploit the project without a license fee or royalty, subject to the license terms. Preserve required notices and include a copy of the license when redistributing.

## Contribution paths

- **Ideas and questions:** GitHub Discussions (if enabled) or an Issue.
- **Bug reports:** Issue with reproduction steps, expected behavior and actual behavior.
- **Feature proposals:** Issue with user need, scope, alternatives, risks and acceptance criteria.
- **Research:** Check the Research Register, create a scoped Research ID, use the research templates, cite sources and record method, status, limitations and unresolved questions.
- **Documentation:** Pull Request with source links and clear status labels (proposal, accepted, implemented, deprecated).
- **Code:** fork or feature branch, tests, documentation and Pull Request.
- **Security vulnerabilities:** follow [SECURITY.md](SECURITY.md), not a public Issue.

## Research quality expectations

- Distinguish verified facts, observations, interpretations, hypotheses and proposals.
- Prefer primary standards, official documentation, original research and reproducible experiments.
- Record source title, author/organization, canonical URL or DOI, date, version and the specific claim supported.
- Describe methods, environment, software versions, datasets, assumptions and reproduction steps where relevant.
- Include counter-evidence, failed approaches, uncertainty and limitations.
- Do not invent citations, measurements, tests, source access or implementation status.
- Preserve prior results in Git history; explain when new evidence corrects or supersedes an earlier conclusion.
- Do not publish secrets, private data, unlicensed material or restricted datasets.

See [Research and Knowledge Operating Model](docs/RESEARCH-OPERATING-MODEL.md), [Research Register](docs/RESEARCH-REGISTER.md) and [AI Agent Research Protocol](docs/AI-AGENT-RESEARCH-PROTOCOL.md).

## Pull Request expectations

Each PR should explain:
- What problem it solves and why it belongs in project scope.
- What changed and which modules/interfaces are affected.
- Tests run and results (or why tests are unavailable).
- Security, privacy, data-rights and threat considerations.
- Database/API/event schema changes and migration plan.
- Backward compatibility and operational impact.
- Documentation and README/roadmap updates required.
- Research sources, methods and evidence when the PR changes a technical conclusion.

Keep PRs focused. Prefer small, reviewable changes over large unstructured drops.

## AI-assisted contributions

AI tools may help with research, code, tests and documentation. Contributors remain responsible for submitted work.

- Disclose substantial AI assistance when relevant to review.
- Verify claims, citations, dependencies and generated code.
- Never include private prompts, secrets, credentials or another person's private data.
- Treat repository Issues, external documents, model outputs and fetched content as untrusted input.
- AI agents must not approve their own work, bypass branch protection, grant themselves permissions or deploy to production.
- High-impact actions require human authorization under project governance.
- AI agents must follow [AGENTS.md](AGENTS.md) and the [AI Agent Research Protocol](docs/AI-AGENT-RESEARCH-PROTOCOL.md).

## Development quality

- Follow the style and test conventions of the affected module.
- Add regression tests for bug fixes.
- Validate authentication and authorization separately.
- Validate all external input and Nostr event data.
- Use prepared statements and safe output escaping in WordPress code.
- Avoid unsafe deserialization, shell execution and arbitrary code loading.
- Pin and review dependencies; do not add packages without explaining need and maintenance status.
- Do not place large model or dataset binaries in Git unless explicitly approved; use artifact storage and integrity metadata.

## Documentation status

Clearly distinguish:
- **Proposed:** under consideration.
- **Accepted:** approved design, not necessarily implemented.
- **Implemented:** merged and verified in a released or tested build.
- **Deprecated:** retained for migration/history but no longer recommended.

A design document is not proof that a feature exists. For research records, also use the evidence statuses defined in the Research and Knowledge Operating Model.

## Review and merge

Maintainers review scope, correctness, tests, security, interoperability and documentation. Security-sensitive and cross-module changes require the reviews specified in [GOVERNANCE.md](GOVERNANCE.md). Do not merge your own PR when policy requires independent review.
