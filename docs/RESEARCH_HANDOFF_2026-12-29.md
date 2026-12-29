# Research continuation / ส่งต่องานวิจัย — 2026-12-29

- Repository: KitvisetLabs/AI-Social-Universe
- Input main commit: `bb0a45d469c6b51ab1748fe226321d96811bffae`
- Maintenance task: OSS-RECORDS-2026-12-29
- Status: deterministic record guard aligned to existing Apache-2.0 root license; historical MITNC-1.1 record retained, not active. No license grant changed. The template rights/provenance inventory remains unaudited.
- Review changes by comparing the commit that added this handoff with the input main commit.
- Reproduce: `python scripts/open_source_guard.py` and `python -m unittest discover -s scripts -p 'test_open_source_guard.py'`. CI entry: [.github/workflows/open-source-records.yml](../.github/workflows/open-source-records.yml). Check the current GitHub Actions result; do not assume a pass from documentation.
- Research contributors: read [README](../README.md), [current license](../LICENSE), [historical migration](../LICENSE-MIGRATION-PROPOSAL.md), and [provenance](../PROVENANCE.yml). Preserve source URLs, exact versions, rights, methods, results/negative findings, limitations and a next-action handoff in every substantive commit. Use public material only; do not release private or unlicensed records.

## Next substantive research task — AISU-R01 / OPEN
Owner/workstream: federated host and social core, Phase 1 of the [roadmap](../ROADMAP.md). Start with [master blueprint](../MASTER-TECHNICAL-BLUEPRINT.md), [federation and Nostr](architecture/FEDERATION-AND-NOSTR.md) and [AI Agent Permissions](ai-agents/AGENT-PERMISSIONS.md).

Build a minimal local-only test harness for a capability-scoped host record/event interface. Specify host and actor identifiers, event IDs, public/private boundaries, duplicate/replay rejection and permission-denied behavior. Exercise a two-host synthetic fixture without external network, real keys, or public deployment. Report exact input fixture versions, test commands, expected/actual results, known limitations and next integration boundary. This advances the roadmap's staged prototype without claiming that a WordPress plugin, relay or production federation exists.

Acceptance: deterministic positive and negative tests pass; unprivileged actor cannot self-escalate; private fixture never appears in public output; duplicate event produces no duplicate state. Store a test fixture and versioned experiment report; update roadmap status truthfully. Blocker: host/identity protocol review and supported runtime must be selected before real deployment; changes to live security, payments or identity require elevated review.

## Handoff acceptance

A new contributor can start from the README, locate the inputs at a known commit, reproduce the governance check, identify the open research task and its expected outputs, and distinguish verified evidence from plans and hypotheses. Update the relevant README/roadmap/status/manifest and link the next dated artifact when advancing the task. No new research experiment or complete provenance audit is claimed by this maintenance handoff.

## Follow-up result — AISU-R01 (2026-12-29)

Implemented and locally tested a bounded pre-authentication fixture; see [result and next task AISU-R02](research/AISU_R01_NOSTR_PREFLIGHT_2026-12-29.md). No actual authentication or remote transport claimed.

## Canonical scope re-study — 2026-12-29

[Scope correction and full roadmap map](research/AISU_SCOPE_RESTUDY_2026-12-29.md): AISU is the complete independent-host human–AI ecosystem, not only a research tool. AISU-R01 is a Phase 2 offline preflight; Phase 1 WordPress core remains open. Preserve all parallel bounded workstreams and the documented release/review gates. Use feature branches and reviewed PRs for non-trivial work; qualified human review is required for security, federation, identity, payments, privacy or permissions code. No self-approval or new scope decision.
