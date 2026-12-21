> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 4: Def Stan 05-138 issue 4 underneath, or 148 rows and what they're really asking

You open the standard. It's 37 pages, which feels manageable. Then you realise that 24 of them are one table, and the table has 148 rows, and each row is a sentence or two beginning "The Supplier shall". Some rows are a single line about network diagrams. One is a list of eight kinds of physical access control. Two are just "Cyber Essentials" and "Cyber Essentials Plus".

It's tempting to treat it as a checklist: start at row one, tick down to row 148, and hand the result to an assessor. Plenty of people do. But the table has a shape, and once you can see the shape you can plan the work, assign owners and spot the controls that will hurt long before you reach them.

This chapter is about that shape. It covers how the standard is built, what changes from level to level, and the shift from protecting MOD's data to keeping the whole organisation running. It quotes control IDs, not control text. The standard is Crown copyright and free on gov.uk; read the rows there.

## What the policy says

[Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) was published on 14 May 2024. It has three working parts.

| Clause | What it does | Status |
|---|---|---|
| 0, Introduction | The CSM is risk-based and proportionate, and takes a "whole enterprise/organisational approach" to cyber resilience | Established |
| 1, Scope | The scope is the supplier's "overarching corporate or enterprise environment", going beyond the information given to it for the contract. Controls are a minimum; a contract may add more, for example in a Security Aspects Letter | Established |
| 2, Cyber Risk Profiles | Four levels: Level 0 Basic (3 controls), Level 1 Foundational (101), Level 2 Advanced (139), Level 3 Expert (144). Each control needs a documented, implemented control "with auditable evidence". Controls that can't apply must be documented and flagged | Established |
| 3, Table 1 | 148 controls, each with an ID, a short name, the levels it applies at and the requirement | Established |

Since March 2026, [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf) replaces the covering text in clauses 1 and 2 with clearer wording, pending a formal up-issue. Table 1 is unchanged. Read the two together.

The standard's own "Changes since previous issue" table is short and telling. Issue 3's annex on MOD Identifiable Information has gone: "MOD Identifiable Information is no longer referenced within the standard". So has issue 3's incident reporting clause, because DEFCON 658 already covers it.

## Think of it like this

Building regulations aren't a list of 148 random rules. They're organised into parts: structure, fire safety, ventilation, drainage, electrics. An inspector walks round a house with that structure in their head. They don't start at regulation one; they look at the roof, then the stairs, then the fuse box.

Table 1 is the same. It looks like a list, but it's organised into four objectives and a set of principles under each. Assessors work by principle. So should you.

## How the table is built

Every control ID is four digits, and the digits mean something.

```mermaid
flowchart LR
    accDescr: How a control ID such as 2402 is read. The first digit is the objective (2 is protecting against cyber attack). The second digit is the principle (4 is system security). The last two digits are the control: 00 is the headline principle and 01 onwards are specific controls.
    ID["Control ID<br/>e.g. 2402"] --> O["First digit: objective<br/>2 = Protecting against<br/>cyber attack"]
    ID --> P["Second digit: principle<br/>4 = System security"]
    ID --> C["Last two digits: control<br/>00 = the headline principle<br/>01 onwards = specific controls"]
```

The objectives and most of the principles follow the NCSC [Cyber Assessment Framework](https://www.ncsc.gov.uk/collection/cyber-assessment-framework) (CAF), with two principles added and Cyber Essentials bolted on the front. The standard doesn't say so; the structure does. MOD's own [mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) includes a CAF v3.1 column, which supports the reading, although it maps only 46 of the 148 rows to a CAF outcome directly. (The lineage is the author's observation; the mapping column is established.)

| ID range | Objective or principle | Nearest CAF principle |
|---|---|---|
| 0001, 0002 | Cyber Essentials, Cyber Essentials Plus | None. The DCC entry ticket |
| 11xx | Governance | A1 |
| 12xx | Risk management | A2 |
| 13xx | Asset management | A3 |
| 14xx | Supply chain | A4 |
| 15xx | Physical access | None. Added by 05-138 |
| 21xx | Resilience policy and process | B1 |
| 22xx | Identity and access control | B2 |
| 23xx | Data security | B3 |
| 24xx | System security | B4 |
| 25xx | Resilient networks and systems | B5 |
| 26xx | Staff awareness and training | B6 |
| 27xx | Personnel security | None. Added by 05-138 |
| 31xx | Security monitoring | C1 |
| 32xx | Proactive security event discovery | C2 (called Threat hunting in CAF 4.0) |
| 41xx | Response and recovery | D1 |
| 42xx | Lessons learned and continuity | D2 |

Within each principle, the control ending 00 is the headline: the principle stated as a requirement. The controls under it get specific. 2400 asks for secure systems in general; 2401 to 2430 say what that means, from secure configuration to patching to who may connect from outside.

Two things follow. If you already work to the CAF, or to an NCSC-shaped security programme, you know the skeleton. And when an assessor says "let's talk about B2", they mean the 22xx rows.

## What each level looks like

Counting the rows in Table 1 by objective gives the shape of each level. Counts are from the standard (established); the characterisation is the author's view.

| Level | Controls | Cyber Essentials | A: managing risk | B: protecting | C: detecting | D: minimising impact | In one line |
|---|---|---|---|---|---|---|---|
| Level 0, Basic | 3 | 1 | 0 | 2 | 0 | 0 | Have Cyber Essentials, obey UK GDPR, be resilient |
| Level 1, Foundational | 101 | 1 | 12 | 75 | 9 | 4 | Do the hygiene, everywhere |
| Level 2, Advanced | 139 | 2 | 18 | 95 | 15 | 9 | Govern it, test it, watch it |
| Level 3, Expert | 144 | 2 | 19 | 98 | 15 | 10 | Watch it all the time, and use intelligence |

Level 0 is short and strange. Its three controls are 0001 (Cyber Essentials), 2314 (UK GDPR compliance) and 2500 (the headline resilience principle). Even at the bottom, the standard asks whether you can keep operating, not just whether you protect MOD's data. That tells you which way issue 4 faces.

Level 1 is where the volume is. It takes the headline control for every principle, plus a long run of technical hygiene in Objective B: account management, configuration, patching, remote access, encryption, email authentication, firewalls. Three-quarters of Level 1 is Objective B. If your Cyber Essentials Plus is genuine across the whole organisation, you'll find a lot of Level 1 familiar.

Level 2 adds 41 controls and swaps three for stronger versions. The additions have a theme. Board-level direction and senior accountability (1101, 1103). Independent assurance of your own controls (1205, 1206). Automation (1301 for asset inventory, 2212 for passwords). Multi-factor authentication as a 05-138 control in its own right (2201), and privileged access management (2203). Data understanding, protection and loss prevention (2301, 2302, 2308, 2309, 2313, 2320). Recovery plans that are tested and backups that are resilient (2503, 2505). Security culture and training (2601, 2602, 2605). A real monitoring and triage capability (3103 to 3106). Incident response plans that are exercised (4101 to 4103), exfiltration tests (4105) and business continuity risk assessment (4201). Level 1 asks whether you do the right things. Level 2 asks whether you can prove it, keep proving it, and notice when it fails.

Level 3 adds six and swaps one: threat intelligence (1204), automated access enforcement (2209), automated identification of unauthorised components (2415), integrity verification (2425), redundancy for operational resilience (4202), and continuous monitoring (3102) in place of the Level 2 monitoring control (3101). Few controls, big running costs, and a harder pass mark: at Level 3 every control must be fully met ([Chapter 6](06-who-assesses-you.md)). [Chapter 10](10-the-last-mile-to-level-3.md) explains why Level 2 is the wall and Level 3 is the cliff edge.

> **Myth: "Each level is the one below plus some extras."** Nearly, but not quite. Level 1 has three controls that drop out at Level 2, because Level 2 replaces them with stronger versions: 2300 gives way to the six Level 2 data controls (2301, 2302, 2308, 2309, 2313, 2320), 2502 to 2503, and 2504 to 2505. Level 3 drops 3101 for 3102. (Which control drops is established from Table 1. Which one replaces it is the author's reading of the row names: the standard doesn't pair them.) So 148 distinct controls exist, but no level has all of them. If you build your register by copying the Level 1 list and adding rows, you'll carry three controls you no longer need and miss the point of the stronger versions.

## From MOD's data to the whole organisation

Issue 3 asked, in effect, "where is MOD's information, and what protects it?" Issue 4 asks "can this supplier keep operating, and protect whatever it handles while it does?"

| | Issue 3 | Issue 4 |
|---|---|---|
| What's protected | MOD Identifiable Information | "Data": any data the supplier handles to carry out its Functions, irrespective of ownership |
| What's in scope | The systems that held or processed MODII | Business-critical operations across the legal entity |
| What the controls aim at | Confidentiality of MOD's information | Resilience of the business, and protection of its Data |
| Who decides the boundary | In practice, the supplier, by ring-fencing | The supplier, but it must justify its choice of business-critical operations |

Sources: [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clauses 1.1, 2.6, 2.7 and "Changes since previous issue"; [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A paras 1.4 and 2.7; [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89). All established.

The phrase that does the work is "business-critical operations". ISN 2026/01 defines them as activities, systems, assets and processes whose loss would have "a material adverse effect" on the supplier's ability to operate. And it puts the judgement on you: "each organisation is responsible for determining and justifying these". That's freedom and responsibility in one sentence. You draw the boundary. You also have to defend it to an assessor.

The reason is stated plainly in the same text: a supplier that protects its own critical operations "in turn, protects its ability to support UK Defence". MOD cares less about whether your email is confidential and more about whether you can still make the part on Monday.

Two more phrases from ISN 2026/01 are worth knowing before [Chapter 7](07-scoping.md).

"Infrastructure-agnostic." The controls apply to your business-critical operations however they're delivered. If they run on someone else's cloud or a parent company's service desk, you still have to show the controls are met, through contracts, technical measures or assurance.

"Applicable to any organisation." Where a control doesn't reasonably fit your operations, you discuss it with your Certification Body, which "can determine a proportionate interpretation without weakening the intent of the standard". That's not a loophole. It's a recognition that an 80-person machine shop and a 30,000-person prime will meet 2203 in very different ways.

## What the standard doesn't tell you

Each row says what, not how. 2402 asks for vulnerability management; it doesn't name a scanner, a frequency for every asset class, or a severity threshold. That's deliberate, and it's where the work is.

It means two suppliers can meet the same control in different ways, and both pass. It also means an assessor has to interpret, and IASME's applicant guidance and the Certification Body's judgement fill the gap ([Chapter 6](06-who-assesses-you.md)). And it means the evidence matters more than the wording. "We do vulnerability management" isn't evidence. A scan schedule, a sample of results and the tickets that closed them are ([Chapter 8](08-building-the-evidence-pack.md)).

Where the standard is specific, take note: penetration testing (2403) carries a minimum frequency, the physical access control (1500) lists examples, and the email control (2315) names the protocols. These are the rows where interpretation runs out.

## What you actually do

**1. Download Table 1 and turn it into a register.** One row per control: ID, short name, levels, objective, principle. Keep the requirement text in the standard, not your copy. You want to read the current version, not last year's paste.

**2. Filter to your target level.** Use the level columns, not "Level 1 plus extras". Check you have 101, 139 or 144 rows.

**3. Group by principle and give each principle an owner.** Not each control. Seventeen owners for seventeen principles is manageable; 144 isn't. Expect many owners to sit outside IT.

**4. Mark the controls that might not fit.** Anything that seems not to apply, or would need an unusual interpretation, goes on a list for your Certification Body and, under clause 2.5, for the Authority at bid time.

**5. Note where you already have evidence.** Cyber Essentials Plus, ISO/IEC 27001 and existing NCSC-shaped work cover a lot. [Chapter 5](05-issue-3-to-issue-4.md) shows how to use MOD's mapping to find out how much.

**6. Read the standard alongside ISN 2026/01.** The covering text has changed even if the table hasn't.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Control register | Every control at your target level, by principle, with an owner | Evidence pack (Chapter 8), gap analysis (Chapter 5) |
| Principle owner list | One named owner per principle | Governance, assessment day (Chapter 9) |
| Interpretation list | Controls that may need a proportionate reading, with your reasoning | Certification Body, Authority, scoping (Chapter 7) |
| Business-critical operations statement | First draft of what your business can't run without | Scoping (Chapter 7) |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Register | Built from Table 1's level columns; row count matches the level | Built from a blog post's list |
| Owners | One owner per principle, including non-IT owners | "IT owns DCC" |
| Interpretations | Listed, reasoned and raised early | Discovered on assessment day |
| Scope words | You can explain "business-critical operations" and "Data" without mentioning MODII | "It's about where the MOD data is" |

## The trap

The first trap is the IT project. DCC is handed to whoever runs IT, because it says "cyber" on the tin. But a fair chunk of Table 1 isn't technical at all: board direction (1101), roles and decision-making (1102, 1103), physical access (15xx), training and culture (26xx), vetting, joiners and leavers, and whistleblowing (27xx), business continuity (42xx). Those need owners who can change how the business runs. IT can't evidence a whistleblowing process it doesn't run.

The second is reading row by row. Teams work down the list, writing a paragraph per control. They end up with 139 paragraphs and no picture of whether, say, their monitoring actually works. Assessors read by principle. If your 31xx answers don't add up to a monitoring capability, it shows.

The third is the data reflex. People trained on issue 3 still ask "does this system touch MOD data?" as the first scoping question. Under issue 4 the first question is "would the business stop without it?" The payroll system holds no MOD data. If it goes down at month end, it's a business-critical operation.

## For bid managers

The standard is organised into four objectives that match the NCSC Cyber Assessment Framework, which many buyers know. Level 1 is hygiene across the organisation. Level 2 adds governance, testing, monitoring and incident response. Level 3 adds continuous monitoring and threat intelligence, which are ongoing services rather than one-off projects.

When a bid asks about your organisational security, the honest answer is your DCC level and its scope. Don't recite controls. Don't promise controls from a higher level unless you've costed running them.

## A note on frameworks

Def Stan 05-138 issue 4 is the framework of record. Its structure follows the NCSC CAF's objectives and principles, which makes the CAF a natural lens for reading it. MOD publishes a [mapping from issue 4 to other frameworks](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), which [Chapter 5](05-issue-3-to-issue-4.md) uses to reuse ISO/IEC 27001 and Cyber Essentials evidence. Several rows read as if drawn from NIST SP 800-171 (replay-resistant authentication in 2215, obscured authentication feedback in 2419 and 2420, mobile code in 2413). That's the author's observation, not a stated source, but it is useful later when Part 4 maps 800-171 and the CIS Controls back to 05-138. Mapped references, never replacements. Map once, comply many.

## Aces High corner

> **Notional example.** Aces High Precision and everyone who works there are fictional. Any resemblance to a real IT manager who also runs the forklift rota is a coincidence they would probably welcome.

Aces High has decided to aim for Level 3 ([Chapter 3](03-how-the-level-is-set.md)). Bethan builds the register: 144 rows, filtered from Table 1's Level 3 column. Then she does step 3 and assigns an owner to each principle, starting with the obvious answer.

Rhys is the IT manager. He is also, for historical reasons nobody can remember, responsible for the forklift rota. Bethan's first pass gives him everything.

Her second pass asks a different question for each principle: who can actually change this, and who would an assessor want to interview about it?

| Principles | Rows at Level 3 | First pass | Second pass |
|---|---|---|---|
| Governance, risk management (11xx, 12xx) | 11 | Rhys | Managing director, with Bethan |
| Asset management, supply chain (13xx, 14xx) | 4 | Rhys | Rhys, with purchasing |
| Physical access (15xx) | 4 | Rhys | Facilities, which is also Bethan |
| Policy, identity, data, system security, networks (21xx to 25xx) | 87 | Rhys | Rhys |
| Staff awareness and training (26xx) | 6 | Rhys | HR |
| Personnel security (27xx) | 5 | Rhys | HR |
| Monitoring and detection (31xx, 32xx) | 15 | Rhys | Rhys, and almost certainly someone outside the firm |
| Response, recovery, continuity (41xx, 42xx) | 10 | Rhys | Bethan, with Rhys |
| Cyber Essentials and Plus (0001, 0002) | 2 | Rhys | Rhys |

Two things came out of it. The first she expected: Rhys still leads on 108 of the 144 rows. That's too many for one person who also has a day job, and it's a finding in itself.

The second she didn't. Thirty-six rows belong to people who'd never heard of Def Stan 05-138: the managing director, HR, facilities and Bethan herself. One of them is 2704, environmental controls. The server cupboard is next to the paint booth, and on hot days Rhys props its door open with a fire extinguisher. Another is 2703, whistleblowing, which Aces High has a policy for and has never told anyone about.

And one is 4202, the Level 3 redundancy control. Bethan reads it and thinks of Dai. There is one Dai. There has only ever been one Dai. What happens to the fetlock line if he doesn't come back from a reboot is a question for [Chapter 7](07-scoping.md), but it's now a question with a control ID.

## Checkpoint

- Have you built your control register from Table 1's level columns, with the right row count?
- Does each principle have an owner who can change how that part of the business runs?
- Do you know which controls belong outside IT, and have those owners been told?
- Have you listed the controls that may need a proportionate interpretation?
- Can you explain issue 4's scope without using the words "MOD data"?

If yes, you know what the standard is asking and who has to answer. Next: [Issue 3 to issue 4](05-issue-3-to-issue-4.md), and how big the gap really is.
