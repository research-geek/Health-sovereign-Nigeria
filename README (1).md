# HealthSovereign

Community-controlled infrastructure for African mental health data.

> **Status: proposal stage (pre-launch).** This repository documents the design for a project proposed to the Mozilla Foundation Fellowship 2027–2028 (Track I, host: Slum & Rural Health Initiative, Nigeria). Nothing described here is deployed yet. See [What exists today](#what-exists-today) for an honest account.

## The problem

Mental health data from African communities is increasingly used to build AI, often without meaningful consent, community control, or any share of the benefits. Communities supply the data while others decide how it is used and who profits.

A live example of the data at stake: GenCurate, a platform run by SRHIN, collects spoken mental health screening data in Hausa, Yoruba and Nigerian Pidgin. Its public privacy notice (version 2026-11-16) says recordings are stored on Google Cloud in the United States and that SRHIN decides how the data is used.

Where data lives and who holds the keys decides who can really say no.

## What we propose to build

Software and governance first, with infrastructure that makes the rules enforceable.

1. **A community governance layer (new software).** A Data Stewardship Council of young people, people with lived experience, Community Health Workers (CHWs) and SRHIN decides who may access data, for what purpose, and what the community receives in return.
   - Access-request workflow: purpose, scope, duration, benefit terms, vote, time-limited release.
   - Per-session consent tiers contributors choose, with easy withdrawal.
   - Split key custody (threshold encryption) so no single operator, including the technical steward, can decrypt data alone.
   - Append-only audit log and a public transparency summary.
2. **In-country hosting.** Staged migration of storage and backup to Nigerian servers, with encrypted backup at a second Nigerian site, hardening, and solar-and-battery backup power.
3. **Field relay nodes, only if needed.** Low-cost solar nodes that store and forward encrypted recordings through outages. We will build these only if SRHIN's field workflow needs offline sync.
4. **GPU capacity, only if justified.** Considered last, as a separate node, only if benchmarks show a real workload (for example local-language speech models) and the Council approves the terms.

## Architecture (planned)

```mermaid
flowchart LR
  A["Contributors and field officers<br/>phones, offline-first"] -->|encrypted sync| C
  A -->|encrypted sync| B["Optional field relay node<br/>solar, store-and-forward"]
  B --> C["Main server<br/>in-country, encrypted storage"]
  C --> D["Encrypted backup<br/>second Nigerian site"]
  E["Data requesters<br/>researchers, AI developers"] -->|access request| F["Governance service<br/>request, vote, log"]
  G["Data Stewardship Council<br/>youth, lived experience, CHWs, SRHIN, independent"] -->|decides| F
  F -->|"scoped, time-limited release<br/>needs threshold of key shares"| C
  F --> H["Append-only audit log<br/>public summary"]
```

## What exists today

| Item                                                                             | Status                                                 |
| -------------------------------------------------------------------------------- | ------------------------------------------------------ |
| Server baseline documented ([docs/infrastructure.md](docs/infrastructure.md))    | Done, as of 2026-12-07                                 |
| Threat model ([docs/threat-model.md](docs/threat-model.md))                      | First draft                                            |
| Council charter ([docs/council-charter-draft.md](docs/council-charter-draft.md)) | Draft for co-design. Not reviewed by the community yet |
| Threshold key-splitting demo ([demo/](demo/))                                    | Educational demo only. Not production code             |
| Governance service (access requests, consent tiers, audit log)                   | Not started. Design only                               |
| Migration off foreign cloud                                                      | Not started                                            |
| SRHIN agreement                                                                  | not started - Conversation initiated                   |
| Co-design with young people, lived-experience advocates and CHWs                 | Not started. Planned as the first milestone            |

## Roadmap (12 months, from June 2027)

- **Q1:** Hosting-and-governance agreement with SRHIN. Form the Council. Co-design consent tiers. Set up split key custody. Ethics and Nigeria Data Protection Act 2023 review.
- **Q2:** Build the access-request, consent and audit service. Begin staged migration with rollback and encrypted in-country backup.
- **Q3:** Go live on local hosting. The Council decides its first real access request. External security review. Train stewards.
- **Q4:** GPU node only if benchmarks justify it. Publish the playbook, consent and benefit-sharing schema, and power guide. Hand over key custody and a maintenance plan.

## Principles

- **Governance before hardware.** Technology enforces community decisions. It does not replace them.
- **Built with the community, not about it.** The documents here are drafts for the people they affect to rewrite.
- **Be honest about limits.** For example, a recording that has been released and copied cannot be recalled by software alone. See the threat model.
- **Work in the open.** Code, schemas, templates and lessons, including failures, will be published.

## Licence

Proposed: code under Apache-2.0 and documentation under CC BY 4.0. **[Not yet applied. Final licences to be agreed in consultation with Mozilla if the fellowship is awarded.]**

## Contact

**Dr. Daniel Okon Usien**, **Managing Consultant**, **Daniel@speedlinkng.com**
