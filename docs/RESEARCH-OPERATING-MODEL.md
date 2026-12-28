# Research and Knowledge Operating Model

**Status:** Proposed operating standard for repository research and documentation.  
**Applies to:** Human contributors, AI agents, maintainers and collaborating organizations.  
**Purpose:** Make AI Social Universe understandable, verifiable, reproducible and continuously extensible without depending on any one conversation, contributor or AI provider.

## 1. Mission of the knowledge system

The repository is both a software project and a long-lived research workspace. Its documentation must allow a new person or AI agent to:

- understand why the project exists and which principles guide it;
- discover the system's components, interfaces, dependencies and constraints;
- distinguish established facts from proposals, hypotheses and unfinished work;
- trace every important conclusion to sources, experiments or decisions;
- reproduce research and implementation tests;
- identify unanswered questions and continue work without repeating completed investigations;
- challenge prior conclusions with better evidence while preserving the historical record.

GitHub is the durable, reviewable project record. Chat conversations, meeting notes and external workspaces may help produce knowledge, but important outcomes are not considered part of the shared project record until they are transferred into the repository.

## 2. Knowledge governance principles

1. **Traceability:** Material claims link to a source, experiment, issue, commit, release or decision.
2. **Epistemic clarity:** Facts, observations, interpretations, hypotheses and proposals are labeled separately.
3. **Reproducibility:** Research describes enough method and environment for another contributor to repeat it where practical.
4. **Versioned knowledge:** Important records have identifiers, dates, status and change history.
5. **Open challenge:** Contributors may question any technical conclusion with evidence and respectful reasoning.
6. **No authority by confidence:** A human title, AI model, popularity score or confident tone does not replace evidence.
7. **Preserve negative results:** Failed experiments and inconclusive results are useful; record them rather than silently discarding them.
8. **Privacy and rights:** Do not publish private data, secrets, unlicensed materials or research outputs that violate consent or access terms.
9. **Modular parallelism:** Independent research lanes may proceed in parallel, then integrate through shared interfaces and explicit synthesis.
10. **Decision separation:** Research can recommend a design; governance determines whether it becomes an approved project decision.
11. **Implementation honesty:** A specification, issue or passing isolated test is not proof of production readiness.
12. **Provider neutrality:** Research methods and records should be usable by contributors using different AI providers and ordinary human workflows.

## 3. Knowledge status vocabulary

Use the following labels consistently. A status describes the evidence state of a claim or artifact, not the value of its author.

| Status | Meaning | What it does not mean |
|---|---|---|
| PROPOSED | A possible question, design or task | Not approved or proven |
| IN_PROGRESS | Work has started and is active | Not a result |
| OBSERVED | An observation was recorded in a stated context | Not necessarily generalizable |
| SUPPORTED | Available evidence supports the conclusion | Not universal proof |
| REPRODUCED | Another contributor repeated the method and obtained materially consistent results | Not proof outside tested conditions |
| INCONCLUSIVE | Evidence does not settle the question | Not a positive or negative result |
| DISPUTED | Credible evidence or interpretations conflict | Not resolved |
| ACCEPTED | Project governance accepted a design or decision | Does not mean implemented |
| IMPLEMENTED | Code or system behavior exists in a specified revision/build | Does not mean production-ready |
| VALIDATED | Defined acceptance tests passed in a stated environment | Not a guarantee for all environments |
| REJECTED | A proposal or hypothesis was not accepted, with rationale recorded | Does not erase historical value |
| DEPRECATED | Superseded; retained for migration/history | Should not be used for new work |
| CLOSED | Work is complete, stopped or no longer active | Does not imply every question is solved |

For research conclusions, prefer OBSERVED, SUPPORTED, REPRODUCED, INCONCLUSIVE or DISPUTED. For architecture, use PROPOSED and ACCEPTED. For implementation, use IMPLEMENTED and VALIDATED with a commit, release or test reference.

## 4. Evidence and source quality

### 4.1 Source preference

Use the strongest source available for the claim:

1. Primary standards, specifications, legislation, official project documentation and original datasets.
2. Peer-reviewed papers, original research, technical reports and reproducible experiments.
3. Official implementation documentation, source code, test suites and maintainer statements.
4. Independent technical analysis with transparent methods.
5. Reputable secondary summaries.
6. Community discussion, forums and anecdotal reports.
7. AI-generated explanations or unsourced summaries.

Lower-ranked sources can identify questions or practical experience, but must not silently replace stronger evidence. For current technical claims, record the version and date because standards, software and prices change.

### 4.2 Citation requirements

For each material external claim, record as applicable:

- author or responsible organization;
- title;
- canonical URL or DOI;
- publication / release date;
- version, section, page or commit;
- access date for mutable web resources;
- exact claim supported;
- limitations or conflicting sources.

Do not cite a search-result snippet as if it were the underlying document. Open and inspect the source. Avoid fabricated citations, invented quotations and references that do not support the associated claim.

### 4.3 Evidence confidence

Use plain-language confidence (high / medium / low) only with an explanation of why. Confidence is not a substitute for evidence. State sample size, test conditions, uncertainty, selection bias and known failure modes where relevant.

## 5. Standard research lifecycle

A substantial investigation should follow this sequence, adapting only when the question is small:

1. **Intake:** Assign a Research ID, owner or workstream, scope and expected deliverable.
2. **Question framing:** Define the question, why it matters, boundaries and measurable success criteria.
3. **Prior-work review:** Search the repository, Issues, PRs, standards, literature and previous experiments.
4. **Baseline:** Record current known facts, system versions, constraints and unknowns.
5. **Method design:** State hypotheses, alternatives, variables, controls, test data, safety and ethics considerations.
6. **Evidence gathering:** Collect primary sources, measurements, code inspection or experiment results.
7. **Analysis:** Separate raw observations from calculations, interpretation and recommendations.
8. **Challenge:** Seek counter-evidence, failure cases, independent review and alternative explanations.
9. **Reproduction:** Ask another contributor or agent to repeat critical methods when feasible.
10. **Synthesis:** Explain what is supported, what remains uncertain and how findings affect other modules.
11. **Decision:** If a project-wide design choice is needed, create an ADR and follow Governance.
12. **Transfer:** Update the research record, register, blueprint, roadmap, tests or implementation documents.
13. **Follow-up:** Create linked tasks for unresolved questions and future validation.

Small exploratory notes may use a shortened lifecycle, but must still include question, source/method, status and limitations.

## 6. Parallel research lanes and integration

Research may be divided into independent lanes such as:

- protocol and interoperability;
- identity, privacy and cryptography;
- AI-agent behavior, safety and evaluation;
- WordPress and application architecture;
- distributed infrastructure and compute;
- education, curriculum and knowledge representation;
- data/model provenance and marketplace design;
- economics, governance, law and operations.

These are examples, not a fixed limit or mandatory team structure. A person or agent may contribute to multiple lanes. Each active lane must have a defined question and Research ID.

Parallel work must not create incompatible assumptions. Each lane should publish its interfaces, dependencies, data formats, threat assumptions and unresolved conflicts. A synthesis record should identify overlaps, contradictions, shared components and integration opportunities.

Do not merge findings merely to create a single narrative. Preserve distinct results when the evidence or assumptions differ.

## 7. Research record and repository map

Use:

- [Research Register](RESEARCH-REGISTER.md) as the index of active, completed and proposed investigations.
- [AI Agent Research Protocol](AI-AGENT-RESEARCH-PROTOCOL.md) for machine-assisted research and handoffs.
- [Research Record Template](templates/RESEARCH-RECORD-TEMPLATE.md) for questions, literature reviews and technical investigations.
- [Experiment Report Template](templates/EXPERIMENT-REPORT-TEMPLATE.md) for tests, benchmarks and prototypes.
- docs/decisions/ for Architecture Decision Records (ADRs).
- docs/architecture/ for system designs and interface contracts.
- docs/security/ for threat models, security requirements and verification.
- docs/ module folders for domain-specific knowledge.
- GitHub Issues for actionable work; Pull Requests for reviewed changes.

Keep raw datasets, large binaries, credentials and restricted material out of ordinary Git commits. Store approved artifacts in suitable storage and commit only lawful metadata, provenance, hashes and access instructions.

## 8. From research to architecture and implementation

Research does not automatically authorize a system change.

- A research result may recommend alternatives and trade-offs.
- An ADR records a proposed or accepted architectural decision, context, alternatives and consequences.
- Governance identifies who may approve the decision.
- A specification defines observable behavior and interfaces.
- An Issue scopes implementation and acceptance criteria.
- A Pull Request supplies code/docs/tests for review.
- A release and validation record establish what was shipped and tested.

Keep links between these records so a feature can be traced backward from code to requirement, decision and evidence.

## 9. Change, disagreement and correction

When new evidence changes an earlier conclusion:

1. Create or update the relevant research record.
2. Identify the exact old claim and the new evidence.
3. Explain whether the old conclusion is corrected, narrowed, superseded or still valid under different conditions.
4. Update affected specifications and ADRs through review.
5. Preserve the previous record in Git history and mark it superseded or deprecated where appropriate.
6. Notify linked workstreams when interfaces, risks or assumptions change.

Do not erase dissenting results, failed experiments or important limitations to make documents appear consistent.

## 10. Quality checklist

Before marking a substantial research item supported or complete, check:

- [ ] The question and scope are explicit.
- [ ] Prior work was searched.
- [ ] Sources are accessible and support the claims.
- [ ] Facts, interpretations and hypotheses are separated.
- [ ] Method, environment and versions are recorded.
- [ ] Counter-evidence and limitations are included.
- [ ] Results are reproducible or the reason they cannot be is stated.
- [ ] Privacy, safety, licensing and data rights were considered.
- [ ] Related modules and open questions are identified.
- [ ] Register and linked documents are updated.
- [ ] Any resulting decision follows Governance.

## 11. Current maturity

This operating model defines how the project intends to manage knowledge. It does not claim that a full research database, automated literature pipeline, agent orchestration service, peer-review system or reproducibility platform has already been implemented. Those are potential future capabilities and must be separately specified, built and validated.
