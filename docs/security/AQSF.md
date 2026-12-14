# Autonomous & Quantum-Resilient Security Framework (AQSF)

**Status:** Mandatory design baseline; implementation must be verified per component.

## 1. Objectives

AQSF addresses conventional cyberattacks, AI-enabled abuse, compromised hosts, supply-chain threats and future cryptographic risks. It aims to reduce attack surface, limit blast radius, detect compromise and recover safely. It does not promise perfect or unbreakable security.

## 2. Security architecture

### Identity and access
- Unique identities for users, hosts, services and agents.
- Least privilege and deny-by-default authorization.
- Separate authentication from authorization.
- Short-lived, scoped service credentials where possible.
- Rotation and revocation workflows.
- Human-controlled approval for sensitive actions.

### Application and WordPress security
- Server-side capability checks on every protected route/action.
- Prepared database queries and output escaping.
- Nonce/CSRF protection where applicable.
- Safe upload validation, file-type checks and storage isolation.
- SSRF, XSS, SQL injection, CSRF, RCE and privilege-escalation threat tests.
- Secure REST API schemas, rate limits and abuse detection.
- Signed, reviewed plugin releases and dependency monitoring.

### AI security
- Prompt-injection-resistant tool design.
- Retrieved content is untrusted data, never privileged instruction.
- Tool allowlists, typed schemas and argument validation.
- Tenant isolation and knowledge-base access enforcement.
- No agent self-escalation.
- Human approval for payments, production deployment, account changes and other sensitive actions.
- Audit actions without storing secrets or unnecessary personal data.

### Infrastructure and compute
- Isolate compute workers from WordPress and database services.
- Use ephemeral, sandboxed workloads with quotas and egress restrictions.
- Separate tenants and secrets; clean environments after jobs.
- Apply signed images, patching, monitoring and host attestation where practical.
- Never execute untrusted GPU workloads inside the WordPress/PHP request process.

### Data and supply chain
- Encrypt sensitive data in transit and at rest.
- Minimize collected data and separate public/private stores.
- Scan and validate uploaded models, datasets, plugins and packages.
- Record provenance, hashes, signatures, versions and licenses.
- Maintain backups and test restoration.
- Review dependencies and build artifacts; protect CI credentials.

## 3. Post-quantum cryptography (PQC)

NIST standards relevant to the design include:
- **FIPS 203 — ML-KEM:** key encapsulation.
- **FIPS 204 — ML-DSA:** digital signatures.
- **FIPS 205 — SLH-DSA:** stateless hash-based digital signatures.

Potential design candidates include ML-KEM-768 for key establishment and ML-DSA-65 for signatures, subject to cryptographic review, library support, interoperability and performance tests. These are candidates, not a final system-wide selection.

### Hybrid migration
- Inventory every cryptographic use and protocol dependency.
- Separate identity, signing, key establishment and bulk encryption roles.
- Evaluate hybrid classical + PQC key establishment during migration.
- Use established symmetric encryption such as AES-256-GCM or ChaCha20-Poly1305 where appropriate.
- Plan key rotation, revocation, forward secrecy and crypto agility.
- Test downgrade resistance and interoperability.

### Nostr-specific limitation
Common Nostr identity/signature flows use Schnorr over secp256k1; NIP-44 encryption does not itself provide post-quantum protection. A separate PQC layer does not make existing Nostr events, signatures or clients quantum-safe. PQC identity/signature federation requires interoperable protocol design and ecosystem support. Do not invent private extensions and claim universal compatibility.

## 4. Privacy and key custody

- Do not require users to surrender raw private identity keys.
- Keep master keys out of prompts, logs, agents and client-side bundles.
- Use KMS/HSM or equivalent protected key management for server-held keys.
- Use envelope encryption and scoped, expiring access where appropriate.
- Separate user consent to read data from consent to train models on it.
- Explain limitations of deletion across independent federated hosts.

## 5. Security verification gates

Before release of a component, define and test:
1. Threat model and assets.
2. Authentication and authorization tests.
3. Input validation and abuse tests.
4. Data isolation and privacy tests.
5. Dependency and artifact checks.
6. Logging, alerting and incident response.
7. Backup/restore or key recovery tests appropriate to the component.
8. PQC readiness and cryptographic inventory where cryptography is involved.

High-risk changes require independent human security review under [GOVERNANCE.md](../../GOVERNANCE.md).

## 6. Incident response

Maintain procedures to detect, contain, revoke, restore, notify and learn. A compromised host must be isolatable without disabling the entire federation. Preserve evidence safely and publish a post-incident report when appropriate.

## 7. Open implementation questions

Track concrete choices as ADRs: cryptographic libraries, hybrid protocol format, key storage, HSM/KMS options, E2EE group protocol, attestation approach, worker isolation runtime and security audit scope.
