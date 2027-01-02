# Open Economy and Host-to-Host Marketplace

**Status:** Proposed product and business architecture.

> [!IMPORTANT]
> **เป้าหมายหลักร่วม • เศรษฐกิจชุมชน เมืองใหม่ และอุตสาหกรรมแห่งอนาคต**  
> ออกแบบการเปิดเผยแหล่งที่มา เงื่อนไขตรวจรับและการจ่ายส่วนแบ่งแก่ผู้ผลิตท้องถิ่น โดยไม่ประกาศขายวัสดุที่ยังเป็นแนวคิด  
> [แผนร่วมจากไร่สู่เมืองและเศรษฐกิจอวกาศ](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/241027f01f703c40ff0cd341f8999d628ac5aa91/docs/LOCAL_CARBON_NEW_CITY_GOLD_AND_SPACE_2027-01-02.md) · [หลักฐานและข้อจำกัด](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/63e6f4612fe098f6b22dde5296b7b7591c6e979c/research/external-sources/2027-01-02-gold-fusion-photonics-and-propulsion.md)

## 1. Principles

- Each host independently chooses which services to offer, prices and terms.
- Users and providers can choose and migrate between hosts.
- Creators receive transparent attribution for value they contribute.
- No mandatory universal revenue split or compulsory central fee is assumed.
- Payment confirmation must come from the payment provider or trusted settlement record—not from a user or AI message.
- Rights, licensing, privacy and local legal requirements apply to every listing.

## 2. Service categories and possible revenue models

### Host infrastructure
1. Hosting and membership plans.
2. Storage for media, documents, knowledge bases and datasets.
3. Backup and disaster recovery.
4. Nostr relay hosting, bandwidth and retention services.

### AI and compute
5. GPU/CPU compute capacity.
6. AI API and model hosting.
7. Personal/page knowledge-base Q&A and agent services.

### Education and knowledge
8. Courses, exams and certificates.
9. Research libraries, databases, analytics and tools.
10. Dataset marketplace and paid APIs.

### Community and business
11. Marketplace transaction services.
12. Community memberships, events and paid groups.
13. Privacy-respecting contextual sponsorship.

### Specialized services
14. Managed security, PQC readiness, audits, hosting and support.
15. Consulting, migration, integration and custom development.

These are optional models, not mandatory features for every host.

## 3. Marketplaces

### AI model registry and marketplace
Support open-source software licenses, open weights, free downloads, paid downloads, subscriptions, hosted inference, API access and custom commercial licenses as distinct offer types. A model being downloadable for free does not automatically make it open source or commercially reusable.

Model metadata should include publisher, rights holder, version, model type, capabilities, languages, size, requirements, benchmark context, limitations, provenance, license, price and artifact integrity data.

### Dataset marketplace
Include schema, origin, collection method, consent/rights, language, quality, coverage, update cadence, license, permitted purposes, pricing and delivery method. Do not list data without appropriate distribution rights.

### Hardware marketplace
Allow listing, sale or rental of GPUs, servers, workstations, memory, storage, networking and related infrastructure. Clearly distinguish physical equipment sale from compute service.

### Compute marketplace
Offers may be priced by GPU-hour, CPU core-hour, memory, storage, inference request/token or completed job. Listings should state hardware, VRAM, software/runtime, region, capacity, availability, price, limits, data handling and service level.

### Distributed AI services
A service may use one host or multiple providers. Scheduler selection should consider hardware compatibility, VRAM, framework, network latency/bandwidth, price, availability, locality, security and reputation. Do not assume unrelated remote GPUs can always be pooled into one efficient accelerator.

## 4. Host-to-host economy

Example transactions:
- Host A purchases GPU capacity from Host B.
- Host B licenses a dataset from Host C.
- Host C purchases backup from Host D.
- Host D purchases security monitoring from Host E.

A host can be both provider and customer. Contracts, service terms, metering and settlement must be explicit.

## 5. Revenue attribution

Track who contributed value: creator, dataset/model owner, hosting host, compute provider, AI/model provider, developer, payment processor and other service participants.

No global split is imposed. An illustrative negotiated split could allocate net revenue among a knowledge owner, host and model provider, but every offer must disclose its actual terms before purchase. Do not treat example percentages as policy.

## 6. Payments and entitlements

Potential payment methods include cards, bank transfer/PromptPay, supported payment gateways, Bitcoin Lightning (including relevant Nostr integrations) and ecash systems where lawful and technically supported.

Required controls:
- Provider-side payment verification.
- Idempotent payment callbacks and reconciliation.
- Entitlement issuance only after verified payment state.
- Scoped credentials and expiring download links.
- Refund, dispute and cancellation workflows.
- Transparent fees, taxes and revenue allocation.
- Audit trail without exposing payment secrets.
- Jurisdiction-specific legal, tax and consumer-protection review.

Never put payment master keys or provider credentials in an AI prompt or browser client.

## 7. Knowledge-base paid Q&A

- Show estimated price and maximum spend before inference.
- Enforce owner access policy and visitor budget.
- Meter actual usage and explain charges.
- Keep source files private unless separately licensed for download.
- Do not invoke expensive AI processing when the visitor lacks authorization or credit.
- Record attribution and revenue shares transparently.

## 8. Trust, abuse and disputes

- Verify publisher identity or organization claims to an appropriate level.
- Scan artifacts and record hashes/signatures.
- Detect counterfeit, malicious or rights-infringing listings.
- Provide reporting, dispute and appeal processes.
- Hosts independently enforce their policies and applicable law.
- A directory may help discovery but must not become the sole gatekeeper for the whole network.

## 9. Open questions

Payment providers, escrow model, marketplace dispute jurisdiction, tax handling, fee model, identity assurance levels, compute verification and standard service contracts require separate ADRs before production use.
