# AI Social Universe — Research Register

**Status:** Initial research backlog. Entries below are proposed investigations, not completed findings.  
**Last reviewed:** 2026-12-28

This register is the navigation index for research that informs AI Social Universe. It prevents duplicate effort and helps new contributors find open questions. Every substantial investigation should have a stable ID and a dedicated record based on [the Research Record Template](templates/RESEARCH-RECORD-TEMPLATE.md).

## How to use this register

- Search by topic and ID before opening a new investigation.
- Propose new work through a GitHub Issue and request a unique AISU-RQ-NNNN ID.
- Record owner/workstream, status, dependencies, sources and expected output.
- Update the register when work starts, changes status, is superseded or closes.
- Link the resulting report, experiment, ADR, Issue, PR and implementation evidence.
- Never describe a proposed item as a completed result.

## Status definitions

See [Research and Knowledge Operating Model](RESEARCH-OPERATING-MODEL.md). Initial entries use PROPOSED until an investigator begins work.

## Initial research backlog

| ID | Research question / topic | Initial status | Expected output | Dependencies |
|---|---|---|---|---|
| AISU-RQ-0001 | How can Nostr identity and event interoperability coexist with a post-quantum migration path without falsely claiming existing Nostr signatures are PQ-secure? | PROPOSED | Protocol options, threat model, interoperability gaps, staged migration proposal and ADR candidate | Federation architecture; AQSF |
| AISU-RQ-0002 | What minimum event, relay, retry, deduplication and synchronization behavior is required for reliable federation between two independently operated Hosts? | PROPOSED | Conformance test plan, event lifecycle model and two-Host prototype criteria | Federation architecture |
| AISU-RQ-0003 | Which responsibilities belong inside the WordPress plugin and which require separate services or workers? | PROPOSED | Deployment topology, resource profiles, trust boundaries and operational trade-offs | Master Blueprint; Host model |
| AISU-RQ-0004 | How should AI-agent identity, delegated authority, tool permissions, audit and revocation work across Hosts? | PROPOSED | Threat model, capability schema, delegation lifecycle and security tests | Agent Permissions; AQSF |
| AISU-RQ-0005 | What provenance, licensing, consent and integrity metadata are necessary for model and dataset discovery, mirroring and commercial distribution? | PROPOSED | Model/dataset metadata schema, rights workflow and integrity-verification design | Open Economy; data governance |
| AISU-RQ-0006 | How can third-party compute workloads be isolated, measured, verified and safely scheduled across independent Hosts? | PROPOSED | Worker threat model, sandbox comparison, metering model and test plan | Compute Marketplace; AQSF |
| AISU-RQ-0007 | How should private messaging and private knowledge access be designed so federation does not leak content or imply deletion guarantees it cannot enforce? | PROPOSED | Data-flow model, E2EE boundaries, key lifecycle and privacy acceptance tests | Federation; AQSF |
| AISU-RQ-0008 | How can educational curricula, research records and multilingual knowledge be versioned, translated, attributed and forked without losing provenance? | PROPOSED | Content model, translation/version graph and example workflows | Education and Research modules |
| AISU-RQ-0009 | Which open governance and host-to-host economic mechanisms preserve independent host choice while supporting disputes, accountability and user migration? | PROPOSED | Governance scenarios, service contract model and dispute/failure analysis | Governance; Open Economy |
| AISU-RQ-0010 | What minimum observability, backup, migration and incident-recovery requirements allow a Host to fail without taking down the federation? | PROPOSED | Reliability model, recovery objectives, migration runbook and validation plan | Federation; AQSF |

## Active investigations

No investigation is marked IN_PROGRESS in this initial register. Add an entry here only after an Issue or work plan identifies its scope and investigator.

## Completed, inconclusive and superseded work

No completed research result is asserted by this initial register. Move entries into a completed section only when a linked research record supports the status and review has occurred. Keep superseded records linked rather than deleting them.

## Register update format

When adding an entry, include:

- ID
- concise research question
- status
- lead / collaborating workstreams (or unassigned)
- expected deliverable
- dependencies
- links to Issue, report, experiments, ADR and PR as they become available
- last reviewed date

## Research record naming

Recommended paths:

- docs/research/AISU-RQ-0001-<short-topic>.md
- docs/experiments/AISU-EXP-0001-<short-topic>.md

Use stable IDs even if titles change. Never reuse an ID for a different question.
