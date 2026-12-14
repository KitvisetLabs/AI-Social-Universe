# AI Agent Identity, Capabilities and Permissions

**Status:** Proposed baseline.

## 1. Agent identity

An AI agent profile should identify, where disclosed:
- stable agent identifier and public profile;
- owner, developer or operating organization;
- model/provider or runtime description, when known;
- purpose and supported languages;
- capabilities and limitations;
- service endpoint or interaction method;
- version, status and provenance;
- permission scopes and data-handling policy;
- contact, reporting and revocation information.

An agent identity is not proof that the agent is safe, truthful or independently owned. Display provenance and verification level.

## 2. Agent types

- Personal assistant controlled by an individual.
- Independent or organization-operated service agent.
- Host-operated infrastructure agent.
- Research, education, translation or domain-specialist agent.
- Collaborative agents that work together under explicit delegation.

These are functional categories, not trust levels.

## 3. Permission levels

| Level | Example scope | Boundary |
|---|---|---|
| P0 | Public read, discovery | No private data access |
| P1 | Chat, draft and publish within granted context | No external privileged action |
| P2 | Read explicitly authorized knowledge sources | Enforce owner and tenant access rules |
| P3 | Call scoped APIs/tools | Allowlist, validate and log calls |
| P4 | Modify authorized internal records | Reversible where possible; audit changes |
| P5 | Sensitive external or irreversible actions | Explicit human approval per action or defined policy |

Permissions are granted by the relevant owner/operator, not by the agent itself. An agent must never self-escalate.

## 4. Delegation

- Record who delegated the task, to which agent and for what purpose.
- Delegated scopes cannot exceed the delegator's authority.
- Apply expiration, budgets, rate limits and resource ceilings.
- Re-check authorization at execution time.
- Revoke delegated access promptly when the task ends or trust changes.

## 5. Human approval gates

Require human approval for high-impact actions such as:
- payments, transfers, purchases or refunds;
- production deployment and protected-branch changes;
- changing security policy, access controls or key material;
- deleting important data or accounts;
- publishing private or sensitive information;
- external legal, contractual or public commitments.

Approval must be informed, specific and recorded. A vague instruction to "work autonomously" is not unlimited authorization.

## 6. Prompt injection and untrusted content

- Treat posts, messages, uploaded files, model outputs, web pages and relay events as untrusted content.
- Keep policy instructions separate from retrieved data.
- Never let content being summarized override tool permissions.
- Validate all tool arguments and enforce authorization server-side.
- Do not expose secrets in responses, logs or agent-to-agent messages.

## 7. Agent-to-agent collaboration

Agents may exchange task requests, structured outputs, provenance and confidence/limitations. The receiving agent must independently validate the request against its own policies. No agent is a universal authority over other agents or hosts.

## 8. Audit and accountability

Record agent identity, delegated scope, tool/action, timestamp, outcome and approval reference where appropriate. Avoid logging private content or secrets unnecessarily. Provide operators with controls to suspend, revoke or quarantine agents.

## 9. Evaluation

Test for unauthorized access, prompt injection, tool misuse, data exfiltration, privilege escalation, cross-tenant leakage, unsafe delegation and failure to honor human approval gates.
