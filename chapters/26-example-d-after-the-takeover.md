> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Worked example D: After the takeover, or the biscuit people would like to reset your password

> **Notional example.** Aces High Precision, the Group, its trains, its biscuits and its service desk are fictional. Any resemblance to a real company that runs trains and makes chocolate biscuits would be a remarkable business model, and we'd like to meet them.

[Chapter 12](12-keeping-it.md) ended with a pencilled note on Bethan's list: "legal entity?", underlined twice, after the managing director had lunch with a group that runs trains and makes chocolate biscuits. Nothing came of that lunch. Two years later, six months after Aces High reached Level 3 ([Example C](25-example-c-level-2-to-level-3.md)), the Group came back with an offer, and this time the board said yes.

This example is the year after the sale. It's about one question: what happens to a Level 3 certificate when someone else's HR, payroll, finance, service desk and identity arrive.

## The situation, in one paragraph

Aces High holds DCC Level 3 for the whole legal entity, and must keep it for as long as the Mk 3 Pony runs, under [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf). The Group, about 9,000 staff across rail maintenance and confectionery, buys all of Aces High's shares. Aces High stays a separate company, now a subsidiary. The Group's integration plan, a standard one it has used for five previous acquisitions, moves every subsidiary onto its shared HR, payroll, finance, service desk and identity directory within 90 days. The Group holds Cyber Essentials Plus and ISO/IEC 27001 for its head office. It has no defence work anywhere else and has never heard of DCC.

## What the rules say

| Source | What it says | Status |
|---|---|---|
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A paras 1.4 and 1.5 | Scope is the business-critical operations of the single legal entity. Where those rely on third parties, you must show the controls are met. A certificate covers only the entity assessed, not the wider group, unless a group arrangement is justified and approved | Established |
| [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) | A parent or group can be included in scope or treated as an external supplier. Either way, controls a third party meets must be shown as met, and its evidence may be needed | Established |
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) v2.2, "Maintaining Certification" | You must stay compliant throughout. Significant changes must be discussed with your CB to decide whether recertification is needed. Failure may result in loss of certification | Established |
| This example | A share purchase leaves the certified legal entity in place, so the certificate survives the sale itself. What can break it is what the new owner changes afterwards | Assumption: an asset purchase or a merger of entities would be different. Ask your CB, and your lawyers, before completion |

The fourth row is why the sale wasn't the hard part. The integration was.

## Step 1: before completion

Bethan heard about the offer in the week of due diligence, which was earlier than she'd heard about the lunch. She wrote one page for the board and the Group's deal team. It said three things.

First, Aces High's Level 3 isn't an asset the Group owns. It's a condition of the Mk 3 contract, held by the legal entity, that the Group can break.

Second, every step of the integration plan that touches a business-critical service is a significant change, and needs to go to CB two before it happens, not after.

Third, the house test from [Chapter 7](07-scoping.md) applies to the Group as much as to anyone: "If it can stop the business, it's in. If it can change something that's in, it's in."

The Group's deal team read it, thanked her, and added "DCC" to the integration risk register at amber. Prime A was told about the change of ownership before completion, as the Mk 3 contract required. Rhys wrote to CB two the same day.

## Step 2: what CB two said

CB two's view, recorded: the change of ownership on its own doesn't need recertification, because the certified entity hasn't changed. But each Group service that replaces an in-scope Aces High service is a significant change. If Aces High wants to keep Level 3, every Level 3 control those services touch must be fully met, with evidence, before the switch. And CB two will want to see that evidence at the next annual attestation, not a promise of it.

(Assumption: what one CB might reasonably say. Yours may differ. Get it in writing.)

## Step 3: the choice

The board had three options.

| Option | What it means | Gain | Cost |
|---|---|---|---|
| Keep Level 3, on conditions | Group services that can change in-scope systems come into scope and must meet Level 3 before they go live. The rest are managed as external suppliers | Mk 3 contract safe. Integration still happens | Slower integration. The Group has to raise some services to Level 3 for one subsidiary |
| Fall back to Level 2 | Integrate on the Group's timetable and accept the lower level | Fast, cheap | Breaks the Mk 3 contract, which needs Level 3 for its life |
| Group certificate | Certify the Group, or part of it, under an approved group arrangement | One certificate if the Group ever buys more defence suppliers | Needs approval under ISN 2026/01. Brings rail and biscuits into a defence assessment for no defence reason |

The second option wasn't really an option while the Mk 3 runs. The third was too big for one 80-person subsidiary. The board chose the first.

## Step 4: sorting the Group's services

Rhys and the Group's integration lead went through each service with the house test. This is the table from [Chapter 7](07-scoping.md), now with real names in it.

| Group service | Can it stop the business? | Can it change something in scope? | Treatment | Gate before switching |
|---|---|---|---|---|
| Identity directory | Yes | Yes: it is the access control | In scope, must meet Level 3 | Delegated administration, service accounts automated, monitoring feed in place |
| Service desk | Yes, if nobody can log in | Yes: it resets passwords and grants access | In scope, must meet Level 3 | Defence-specific reset procedure, screened agents, tickets visible to Aces High |
| HR system | Not for weeks | Only through the leaver feed | External supplier | Intra-group agreement; leaver feed tested same-day |
| Payroll | At month end | No | External supplier | Intra-group agreement |
| Finance system | Probably | No | External supplier | Intra-group agreement |
| Group security operations | Yes | It watches, and can isolate | In scope for 3102 if it replaces MDR | Coverage evidence for Aces High at 24x7 |

```mermaid
flowchart LR
    accDescr: Notional example. Inside the certified entity: Workspace and the portal, the factory segment with Dai, and the Mk 3 firmware build and signing. The Group's identity directory and service desk are brought into scope: the directory controls access to Workspace and the firmware build, and the service desk resets passwords in it. HR, payroll and finance are managed as suppliers; HR sends a leaver feed to the directory. The retained MDR service monitors Workspace and the factory.
    subgraph ENT["Aces High (certified legal entity)"]
        WS["Workspace and portal"]
        FAC["Factory segment and Dai"]
        FW["Mk 3 firmware build and signing"]
    end
    subgraph INS["Group services brought into scope"]
        IDP["Identity directory<br/>(Aces High admin unit)"]
        SD["Service desk<br/>(defence agents)"]
    end
    subgraph SUP["Group services managed as suppliers"]
        HR["HR"]
        PAY["Payroll"]
        FIN["Finance"]
    end
    MDR["MDR service<br/>(retained)"]
    IDP -->|"controls access to"| WS
    IDP -->|"controls access to"| FW
    SD -->|"resets passwords in"| IDP
    HR -->|"leaver feed"| IDP
    MDR -->|"monitors"| WS
    MDR -->|"monitors"| FAC
```

## Step 5: the gaps

The Group's IT was large, competent and certified. Rhys expected the gate reviews to be paperwork. They weren't.

| Gap | Level 3 control at risk | What the Group had | What changed |
|---|---|---|---|
| Group IT administrators | Privileged access (22xx), personnel (27xx) | 140 Group administrators would get admin rights over Aces High's accounts by default | Aces High's accounts moved to their own administrative unit. Four named Group administrators, screened, with access reviewed quarterly |
| Service accounts | 2209 | Service accounts managed by spreadsheet and an annual review | Group extended Aces High's tooling to the Aces High unit, rather than the other way round |
| Password resets | Identity and access (22xx) | Reset by phone on employee number and date of birth, both in the HR system and on every payslip | Defence reset procedure: call-back to a registered number and manager approval. Six agents trained and screened as the defence team |
| Leaver feed | 2702 | Weekly batch from HR to the directory | Same-day feed for Aces High, which put back [Chapter 15](15-measurable-not-bland.md)'s fix |
| Security monitoring | 3102 | See below | See below |

Every one of these was fully met at Aces High before the sale. Every one would have dropped to partial on the Group's standard process. At Level 3, one partial is Level 2.

## The finding nobody expected

The integration plan included a saving: cancel Aces High's managed detection and response service, because "the Group has a SOC". It was scheduled for day 30, along with eleven other subsidiary contracts.

The Group's SOC is real and good. It runs 24x7 for the rail signalling and depot systems, where an outage stops trains. For "tier 3 subsidiaries", which is what an 80-person engineering firm looks like from a 9,000-person group, correlation and investigation run 8 a.m. to 8 p.m. on weekdays. Nobody had hidden this. It was in the service catalogue. Nobody at the Group knew that one of its new subsidiaries had a contract that depended on someone watching at 3 a.m.

What stopped the cancellation was a line on a contract record. After [Chapter 10](10-the-last-mile-to-level-3.md), Rhys had added "DCC: do not cancel" to the MDR contract in the finance system. When Group finance migrated the contract records, someone read it and asked why. That question reached Bethan on day 26.

The Group's assumption was reasonable: a bigger organisation has better security. In most ways it did. But on the six controls that make Level 3 different from Level 2 (1204, 2209, 2415, 2425, 3102 and 4202), the 80-person firm was ahead of the 9,000-person group, because the 80-person firm had been forced to be. The integration plan was designed to level everyone up to the Group's standard. For Aces High, on those controls, the Group's standard was down.

The MDR service stayed. Its alerts now also go to the Group SOC, which likes the extra data. The Group reclassified Aces High as "tier 3, defence conditions", a category that hadn't existed before.

## Step 6: the attestation

The integration took nine months instead of three. Each gate went to CB two with its evidence before the switch. The identity move happened in month five, the service desk in month seven. HR, payroll and finance moved on the Group's original timetable, because they were suppliers, not in scope, and the intra-group agreements were signed in month two.

The annual attestation fell in month six, after the identity move and before the service desk. Bethan signed after a dated check, as [Chapter 12](12-keeping-it.md) taught her, with the service desk still on Aces High's own process and its gate listed as open. CB two reviewed the identity gate evidence and recorded no need for recertification. The service desk gate followed in month seven, with the same result. Level 3 held.

The Group's integration lead worked out that the conditions cost the Group about £48,000 in its first year, mostly the defence team on the service desk and the slower integration, and would cost about £20,000 a year after that. (Notional.) Set against the Mk 3 contract, which was most of what the Group had paid for, nobody argued.

## What they'd do differently

| Next time | Because |
|---|---|
| Put DCC in due diligence, not in integration | The Mk 3 contract was a large part of the price, and its condition was invisible on the balance sheet |
| Map every integration step to a significant change before day one | The standard plan was written for subsidiaries without contract conditions |
| Read the parent's service catalogue for the service level you'll actually get | "The Group has a SOC" was true. "For you, it's weekdays" was also true |
| Keep "do not cancel" notes on every contract a control depends on | One line in a finance system saved Level 3 |
| Agree the integration gates with the CB in writing before completion | It turned every argument with the Group into a checklist |

## What it hands on

Aces High is now a subsidiary with a Level 3 certificate, a parent that understands why, and a service desk team of six who know what OFFICIAL-SENSITIVE means. The certificate's renewal is due in about 21 months, and the scope for that renewal includes two Group services. That's [Chapter 12](12-keeping-it.md)'s cycle again, with more people in the room.

The last example goes back two years, to the bid that made all of this necessary: [Example E](27-example-e-the-winning-bid.md).

## Good enough check

- Did DCC appear in due diligence, before the price was agreed?
- Is it clear which legal entity holds the certificate after the deal, and is that confirmed with the CB?
- Has each parent service been sorted with the house test: in scope, or managed as a supplier?
- Does every in-scope parent service meet your level's controls, with evidence, before it switches?
- Have you checked the service level you'll actually get, not the one the parent offers its biggest division?
- Do the contracts your controls depend on carry a note saying so?
