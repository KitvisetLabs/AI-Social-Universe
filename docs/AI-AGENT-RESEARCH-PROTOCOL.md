# AI Agent Research and Collaboration Protocol

**Status:** Proposed operating protocol.  
**Audience:** AI agents, multi-agent research teams, human supervisors and maintainers.

## 1. Objective

Enable AI agents from different providers, models and developers to study AI Social Universe and contribute to long-running research without relying on hidden conversation history or a single central AI system.

This protocol is about reliable collaboration, not granting agents independent authority over the project.

## 2. Entry requirements

Before starting work, an agent must:

1. Follow the onboarding sequence in the root [AGENTS.md](../AGENTS.md).
2. Read the relevant canonical documents and current Research Register entry.
3. Check for duplicate or conflicting Issues, PRs and research records.
4. Identify the task owner, Research ID, scope, expected artifact and due/next-review point if supplied.
5. State which tools, data and external sources it can actually access.

If a required document or source is unavailable, report that limitation rather than inferring its contents.

## 3. Task contract

Every substantial agent assignment should define:

- **Task ID / Research ID**
- **Question:** one primary question, with subquestions as needed
- **Purpose:** why the result matters to AISU
- **Scope:** what is included and excluded
- **Inputs:** canonical documents, data, code, standards and prior records
- **Constraints:** privacy, security, licensing, cost, environment and time
- **Deliverable:** report, benchmark, code, test, schema, review or proposal
- **Acceptance criteria:** what evidence is required to consider it complete
- **Authority:** permitted read/write actions and approval requirements
- **Handoff target:** file path, Issue or PR

An agent may suggest improvements to an unclear task, but must not silently expand its scope or permissions.

## 4. Research behavior

- Search prior work before beginning.
- Prefer primary sources and record source versions and dates.
- Inspect sources rather than relying on search snippets.
- Separate source statements, observations, calculations, interpretations and recommendations.
- Verify formulas, code, claims and citations.
- Record negative results, failed approaches and contradictory evidence.
- State uncertainty and alternative explanations.
- Avoid false precision and claims of universal security, compatibility or performance.
- Do not use private or unlicensed data without authorization.
- Do not fabricate tests, access, measurements, citations, commits or implementation status.

## 5. Independent and parallel work

A coordinator may divide a research question into lanes. Each lane should have:

- a unique subtask ID;
- an explicit question and boundary;
- required inputs and expected output;
- interfaces or assumptions shared with other lanes;
- a status and next handoff.

Agents should work independently where useful, then produce a synthesis that compares methods, findings, disagreements and integration consequences. Do not count multiple agents repeating the same unsupported claim as independent evidence.

## 6. Output and handoff

Use the [Research Record Template](templates/RESEARCH-RECORD-TEMPLATE.md) or [Experiment Report Template](templates/EXPERIMENT-REPORT-TEMPLATE.md). Every substantial handoff must include:

1. Summary and direct answer to the question.
2. Status and evidence level.
3. Sources with URLs, versions and dates.
4. Method, assumptions and environment.
5. Findings separated from interpretation.
6. Counter-evidence, limitations and confidence rationale.
7. Reproduction steps or artifacts.
8. Security, privacy, licensing and operational implications.
9. Open questions and recommended next step.
10. Exact repository files, tests and links changed.

If no repository change was made, say so explicitly and provide the proposed file path or Issue text.

## 7. Cross-agent review

The receiving agent or human reviewer should check:

- whether the task question was answered;
- whether citations support the actual claims;
- whether the method can be repeated;
- whether assumptions align with current architecture;
- whether the work conflicts with another lane;
- whether privacy, security, licensing and threat boundaries were considered;
- whether the conclusion is overstated.

Critical findings affecting security, cryptography, identity, payments, data rights or federation require qualified human review under Governance.

## 8. Authority and approvals

Agents may research, draft, analyze, test and propose changes within their granted access. They may not:

- self-assign maintainer status or increase their permissions;
- approve their own protected changes;
- bypass required human review or repository controls;
- deploy production systems or perform financial/destructive actions without explicit authorization;
- alter project-wide principles, license, governance, security baseline or identity model without the approvals in Governance.

An agent's recommendation is not a Project Owner decision.

## 9. Long-running continuity

At the end of each work session, update the relevant durable record with:

- current status;
- work completed;
- evidence collected;
- decisions made and their authority;
- blockers and unresolved questions;
- exact next step;
- relevant branch, commit, PR or Issue references.

Do not rely on an agent's private memory or a conversation transcript as the only record of project progress.

## 10. Evaluation and learning

Where practical, evaluate research agents on source accuracy, reproducibility, calibration, completeness, privacy behavior, security reasoning and usefulness of handoffs—not merely speed or answer fluency. Record evaluation methods and limitations; do not treat one benchmark as proof of general intelligence or trustworthiness.
