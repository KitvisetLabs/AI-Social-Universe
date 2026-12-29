# AISU-R03 — Whole-system module and interface traceability (2026-12-29)

**Scope:** Architecture research fixture, not implementation or an approved ADR. **Input:** KitvisetLabs main commit `e7a0dded990f8db14081a803fa4e662a053afdf4`. The previous scope clarification PR #2 is separate and remains unmerged; this experiment does not alter its documents. The target remains the entire federated human–AI digital ecosystem with independent WordPress hosts and Nostr interoperability, not only the research module.

## Source attribution and method

The [17 exact module names](./module_registry.json) are taken as schema labels (not copied implementation) from KitvisetLabs [Master Technical Blueprint §4.2](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/MASTER-TECHNICAL-BLUEPRINT.md) and linked per module to [Roadmap](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/ROADMAP.md), [federation architecture](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/architecture/FEDERATION-AND-NOSTR.md), [agent permissions](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/ai-agents/AGENT-PERMISSIONS.md), [AQSF](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/security/AQSF.md) and [open economy](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/economy/OPEN-ECONOMY.md) as appropriate; pinned input commit, accessed 2026-12-29; rights-cleared original KitvisetLabs material Apache-2.0; third-party rights unchanged. The registry's earliest-phase/runtime/dependency fields are research mappings, not final scheduling or API decisions.

WordPress Documentation contributors [Plugin Basics](https://developer.wordpress.org/plugins/plugin-basics/), [User Capabilities](https://developer.wordpress.org/plugins/security/checking-user-capabilities/) and [REST route registration](https://developer.wordpress.org/reference/functions/register_rest_route/), living documentation accessed 2026-12-29, informed the proposed Phase 1 local plugin/module registry and protected-route review requirements. Official [documentation license](https://make.wordpress.org/docs/licensing/) distinguishes general CC0 content from GPLv2-or-later code snippets; no snippets or WordPress source copied. Before actual plugin work, choose supported WordPress/PHP releases and verify component license obligations against [WordPress software license](https://wordpress.org/about/license/); do not assume Apache-2.0 relabels WordPress-derived code.

AISU-R01 [prior result](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/docs/research/AISU_R01_NOSTR_PREFLIGHT_2026-12-29.md) is the sole implemented subset: offline Nostr preflight, not actual authentication, public relay or WordPress plugin. New research code is standard-library Python 3.12.16; no upstream code reused.

## Actual bounded result

- 17/17 canonical module names and order matched automatically against the pinned blueprint. **16 proposed modules; 1 partial offline Nostr fixture; 0 production claims.**
- Four original interface traceability fixtures identify candidate boundaries: host-local post → Nostr event, controlled source Q&A → model router, dataset artifact → billing/entitlement, compute offer → isolated job. Every interface has explicit required fields, gates and source references; all set design-only and public publication eligibility false. They are not wire schemas or endpoints.
- Local validator passed; 8/8 regression cases passed, including canonical omission and duplicate ID, false implementation/evidence claims, broken dependencies, incomplete source rights attribution, and draft publication prohibition. In-memory execution used exact data and blueprint text because the selected environment was read-only. CI runs the same tests on committed files. This does not validate production security/identity/federation, PHP runtime, complete interoperability or license compliance.

## Reproduce

From repository root:
```sh
python scripts/validate_module_registry.py
python -m unittest discover -s scripts -p 'test_module_registry.py' -v
```
The [validator](../../scripts/validate_module_registry.py), [tests](../../scripts/test_module_registry.py) and [module/contract data](module_registry.json) are original research artifacts. Each record carries creator/path/version/date/rights metadata, status, runtime mapping, next acceptance and review requirement. Future additions require preserving module coverage and updating evidence labels only for actual verified results.

## Next research handoff

Continue AISU-P1 local modular WordPress host/social-core requirements in parallel with AISU-R02 BIP-340 verifier review and NIP mapping. Work on education, research, knowledge, agent, marketplace/economy and compute interfaces in bounded parallel lanes while preserving roadmap dependency and release gates. First P1 artifact: local plugin skeleton and versioned module registry, selected supported WP/PHP environment/rights, test login/capability/migration behavior; no live deployment. For R02 and any security/identity/federation/permission/payment code, qualified human review before merge is required by [GOVERNANCE](https://github.com/KitvisetLabs/AI-Social-Universe/blob/e7a0dded990f8db14081a803fa4e662a053afdf4/GOVERNANCE.md). No money, external service or public endpoint use in this fixture.
