# Security Policy

## Reporting a vulnerability

Do not disclose exploitable vulnerabilities in public Issues, Discussions or Pull Requests.

Use GitHub's private vulnerability reporting feature if enabled for this repository. If it is unavailable, contact the repository owner/maintainers through a private channel listed in the GitHub organization profile. Include affected component/version, impact, reproduction details and a safe proof of concept. Do not include real user data, credentials or destructive payloads.

Maintainers should acknowledge reports, coordinate triage and remediation, and agree on disclosure timing with the reporter. Do not promise a fixed response time until a staffed security process is established.

## Security objectives

AISU must be designed to reduce attack likelihood and impact, contain compromise and support recovery. No system can be promised 100% secure.

Baseline requirements:
- Secure authentication, authorization and session management.
- Least privilege for users, hosts, services and AI agents.
- Server-side permission checks on every protected operation.
- Input validation, output escaping, CSRF protection and safe database access.
- Rate limiting, abuse controls and audit trails.
- Encryption in transit and at rest for sensitive data.
- Secure secret storage; never commit secrets or expose master keys to agents.
- Signed and reviewed releases, dependency scanning and supply-chain controls.
- Sandboxing and isolation for plugins, tools and compute workloads.
- Backup, restore, incident response and key revocation plans.
- Threat modeling for identity, federation, messaging, marketplaces, payments and compute.

## High-risk areas

Special review is required for:
- Nostr event validation, signature handling and relay trust.
- Cross-host identity and authorization.
- E2EE messaging and key management.
- WordPress REST endpoints, hooks, uploads and plugin updates.
- AI prompt injection, tool execution and knowledge-base data leakage.
- Model and dataset artifact ingestion and distribution.
- Payment callbacks, entitlement grants, refunds and settlement.
- Host Worker, container runtime, GPU access and tenant isolation.
- Cryptographic key lifecycle and post-quantum transition.

## AI-specific security

- Treat external content, retrieved documents, user uploads and model outputs as untrusted data.
- Separate trusted system instructions from retrieved content.
- Restrict tools to explicit scopes and validate arguments server-side.
- Require human approval for sensitive external or irreversible actions.
- Prevent agents from escalating permissions or accessing unrelated tenant data.
- Log meaningful actions without logging secrets or unnecessary personal data.

## Post-quantum readiness

Use cryptographic agility and plan controlled migration. NIST FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA) are standardized PQC algorithms for suitable functions. Selection, parameter sets, hybrid modes and implementation libraries must be reviewed and tested. Do not claim that existing Nostr Schnorr/secp256k1 identities or NIP-44 encryption are post-quantum secure. See [AQSF](docs/security/AQSF.md).

## Incident response

For a confirmed incident:
1. Triage scope and severity.
2. Contain affected services, credentials, hosts or artifacts.
3. Revoke or rotate compromised keys and tokens.
4. Preserve relevant logs and evidence while minimizing personal data.
5. Restore from verified backups where necessary.
6. Notify affected operators/users as required.
7. Publish a post-incident report with root cause and preventive actions when safe.

## Supported versions

No production release has been declared yet. Once releases begin, this section must list supported versions and security-update policy.
