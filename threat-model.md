# Threat model (first draft)

Status: draft for review by an independent security reviewer and, later, by the Data Stewardship Council. Legal points are flagged for review by qualified counsel.

## What we protect

- Audio recordings of people answering mental health screening questions. **Voice is itself identifying**, so replacing names with codes does not make recordings anonymous.
- Transcripts, participant details entered by field officers (age, gender, language, dialect, location), and account details.
- The decision record: who requested data, who approved, and on what terms.

## Who we worry about

| Actor                                                 | Concern                                                                  |
| ----------------------------------------------------- | ------------------------------------------------------------------------ |
| Outside attacker                                      | Breaks into servers, backups or devices                                  |
| Insider or operator (including the technical steward) | Reads or copies data without community approval                          |
| Foreign provider or foreign legal process             | Access to data held in another jurisdiction                              |
| Data requester                                        | Receives approved data, then misuses or re-shares it                     |
| Someone with power over a contributor                 | Pressure, stigma or coercion if a person's mental health data is exposed |
| Key-holder problems                                   | Loss, collusion, coercion or unavailability of key-holders               |
| Capture of the Council                                | Powerful members or organisations steer decisions                        |

## Threats and planned responses

| #   | Threat                                         | Planned mitigation                                                                                                                                                                            | Residual risk                                                                                    |
| --- | ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| 1   | Server compromise                              | Hardening, patching, full-disk encryption, application-level encryption, network segmentation, external security review                                                                       | A determined attacker with long access may still succeed. Reviews reduce, not remove, this       |
| 2   | Operator reads data alone                      | Envelope encryption with per-dataset keys. Master key split with threshold sharing (for example 3 of 5) among Council members, SRHIN and an independent party. Operator holds no complete key | Operators can still see metadata and may influence tooling. Audits and code transparency help    |
| 3   | Foreign access (US cloud)                      | Move storage and backup to in-country servers. Encrypted offsite backup stays in Nigeria                                                                                                      | Software dependencies and updates may still call external services. Inventory and minimise them  |
| 4   | Device theft (phones, relay nodes)             | Encrypt on capture, store and forward, delete after confirmed receipt, tamper-evident enclosures, remote revoke of device keys                                                                | A stolen device may hold recent encrypted data. Short retention on devices limits this           |
| 5   | Loss or failure of key shares                  | Document recovery procedure, share rotation, enough shares so one or two losses do not block access, periodic recovery drills                                                                 | Too many losses means data cannot be unlocked. This is a deliberate trade-off                    |
| 6   | Collusion of enough key-holders                | Mixed membership, conflict-of-interest rules, public logs of every release                                                                                                                    | If a threshold of key-holders collude, the design can be overridden                              |
| 7   | Approved requester misuses or re-shares data   | Narrow scope, time limits, data use agreement with audit rights, watermarking or per-release codes where practical, publish a summary of releases                                             | **Software cannot recall data once copied.** Consequences rest on agreements and reputation      |
| 8   | Re-identification from voice or small datasets | Treat audio as personal data throughout. Limit release of raw audio. Prefer derived or transcribed data when it meets the purpose. Review small cell sizes                                    | Voice cannot be fully anonymised                                                                 |
| 9   | Model training leaks or reuses data            | Training only for Council-approved purposes. Record which data went into which model. Model weights governed by the Council                                                                   | Removing one person's influence from a trained model is unsolved. Be clear about this in consent |
| 10  | Power or hardware failure                      | UPS, solar and battery backup, RAID, encrypted backups with tested restores                                                                                                                   | Long outages or site loss remain possible                                                        |
| 11  | Council capture or burnout                     | Compensation, term limits, rotating chair, published decisions, independent member                                                                                                            | Needs ongoing community attention, not technology                                                |
| 12  | Coercion of contributors                       | Voluntary consent with clear tiers, easy withdrawal, no penalty for refusing, safeguarding contact                                                                                            | Social pressure outside the system is hard to detect                                             |
| 13  | Supply chain (software dependencies, firmware) | Pin and review dependencies, open-source tooling, verify downloads, record versions                                                                                                           | Zero-day flaws and compromised upstream packages                                                 |

## Assumptions and open questions

- Data of people under 18 is out of scope. The platform is for adults only. **[Confirm with SRHIN.]**
- Legal basis, cross-border transfer rules and health research ethics requirements under the Nigeria Data Protection Act 2023 and national ethics rules need review by counsel. **[Name adviser.]**
- Safeguarding: what happens when a recording discloses risk of self-harm. Needs a protocol from clinicians, not from engineers. **[Owner: SRHIN clinical lead.]**
- Whether SRHIN's platform runs any speech recognition today, which changes what data flows to which systems. **[Ask SRHIN.]**

## What this project will not claim

- That data is "unhackable".
- That a released dataset can be taken back.
- That removing a person's data from an already trained model is fully possible.
