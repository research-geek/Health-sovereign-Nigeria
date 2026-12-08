# Data Stewardship Council: draft charter

**Status: draft written by the technical proposer before any community consultation.** It exists to give people something concrete to change. Every clause below should be rewritten by the people it affects, starting with young people, people with lived experience and Community Health Workers (CHWs). Nothing here has been agreed by SRHIN or any community member. **[Update this line after the first co-design session.]**

## 1. Purpose

The Council decides who may access mental health data collected on the platform, for what purposes, on what terms, and what the community receives in return. It exists so these decisions are made by the people the data describes, not by whoever operates the servers.

## 2. Membership (proposed 9–11 people)

| Seats          | Who                                                                  | Notes                                            |
| -------------- | -------------------------------------------------------------------- | ------------------------------------------------ |
| 3–4            | Young adults (18+) with lived experience of mental health conditions | Majority voice sits with contributors            |
| 2–3            | Community Health Workers                                             | Work with communities directly                   |
| 2              | SRHIN representatives                                                | One programme, one clinical or safeguarding lead |
| 1              | Independent member (ethics, law or data protection)                  | Not employed by SRHIN or the technical operator  |
| 0 (non-voting) | Technical steward                                                    | Runs systems, explains options, holds no vote    |

Adults only, to match the platform's current 18+ rule. Members' identities may be kept confidential to the extent they request.

## 3. Selection, terms and pay

- Seats for lived-experience and CHW members are filled through an open call run with SRHIN and community networks, then confirmed by the existing members. **[Co-design this process.]**
- Terms of 2 years, renewable once, staggered so not everyone changes at once.
- Members are **paid** a sitting fee and reimbursed for transport and data costs. Participation must not depend on unpaid labour. **[Set amount with the host. Budget line.]**

## 4. How decisions are made

- Quorum: at least two-thirds of voting members, including at least one lived-experience member and one CHW.
- Ordinary decisions: simple majority of those present.
- **Decisions needing a two-thirds majority:** releasing raw audio, any commercial use, AI model training, changing this charter, replacing key-holders.
- Chair rotates every 6 months and is not an SRHIN or operator representative.
- Members with a conflict of interest declare it and step out of that decision.

## 5. Reviewing an access request

A request must state: who is asking, purpose, exact data scope, duration, whether it will be used to train or tune a model, how data will be stored and protected, and the benefit the community would receive.

The Council considers:

1. Is the purpose consistent with what contributors agreed to in their consent tier?
2. Could the data be re-identified, given that **voice is identifying**?
3. Is a lesser release enough (transcripts, summaries or aggregates instead of audio)?
4. What does the community receive, and who decides how it is used?
5. Can the requester be held to the terms, and what happens if they break them?

Outcomes: approve, approve with conditions, request more information, or refuse. A refusal needs no justification beyond a short note.

## 6. Contributor consent (starting point for co-design)

Contributors choose per session, and can withdraw going forward:

- **Tier 1:** Clinical or public health research by approved institutions.
- **Tier 2:** Non-commercial research including approved model development.
- **Tier 3:** Wider use, including commercial, only under Council terms.

Withdrawal stops future releases. It cannot recall data already released or remove influence from an already trained model. Contributors must be told this plainly before they choose.

## 7. Benefit-sharing (options to discuss)

Payment into a community fund from access fees, payments to contributors, co-authorship, free model or tool access for local clinics, and training or equipment. The Council should agree the rule **before** the first request arrives.

## 8. Key custody

- Decryption keys are split so no single person, including the technical steward, can release data alone. Proposed starting point: 3 of 5 shares held by Council members, SRHIN and an independent party.
- Key-holders are named in the public record. Shares are rotated when a holder leaves.
- Recovery and drill procedures are documented and tested at least once a year.

## 9. Transparency

- Every request, vote and release is written to an append-only log.
- A plain-language summary of decisions is published at least every six months, without revealing anything about individuals.

## 10. Safeguarding

Recordings may disclose risk of harm. SRHIN's clinical lead owns the response protocol. **[To be written with clinicians. The technical team does not write this.]**

## 11. What the technical operator may and may not do

- May: run, secure and back up systems, report problems, publish logs and documentation.
- May not: access data without a Council-approved release, change consent settings, or hold a complete decryption key.

## 12. Amendments and disputes

- Changes need a two-thirds majority and are published.
- Contributors can raise concerns with the independent member, who reports to the Council.
- Review the whole charter after 12 months.

## Open questions for the first co-design session

1. Who should sit on the Council, and who is missing?
2. What is a fair payment for members?
3. Which uses of data would contributors never accept?
4. What benefits matter most to the community?
5. What would make you trust, or stop trusting, this process?
