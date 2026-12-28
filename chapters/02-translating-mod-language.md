> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 2: Translating MOD language, or what the contract is actually asking you to do

An invitation to tender has arrived. It runs to several hundred pages, most of them about delivery schedules and pallet labelling. Somewhere in the middle, between the liquidated damages and the packaging specification, are four lines that matter to you. One quotes DEFCON 658. One gives a Risk Assessment Reference. One says the Cyber Risk Profile is "Level 2, as defined in DEFSTAN 05-138". And an annex is a Security Aspects Letter that wants a signature.

You know what an information security management system is. You can talk about threat models in your sleep. But nobody ever sat you down and explained what a DEFCON is, who "the Authority" is when your customer is a prime, or why the Security Aspects Letter and the Cyber Risk Profile seem to describe the same contract in two different languages.

This chapter is the phrasebook. It translates the MOD terms you will meet into plain security terms, says what each one obliges you to do, and points to where it is defined. Most of the confusion in DCC comes from treating two of these terms as if they were one.

## What the policy says

There is no single glossary. The terms are defined across a Defence Standard, a family of contract conditions, a run of Industry Security Notices (ISNs) and some guidance pages that change more often than you'd like. These are the ones that matter.

| Source | What it defines | Status |
|---|---|---|
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clauses 1 and 2 | Scope, the four Cyber Risk Profiles, and the working meanings of "Functions" and "Data" | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A | Interim replacement for the standard's covering text: "business-critical operations", the single legal entity, group certification | Established |
| [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), paras 3 to 22 | Security Aspects Letters and the standard contractual security conditions, including DEFCON 658, 660, 531 and 659A | Established |
| [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), paras 7 to 11 | Risk Assessments, RARs and annual SAQ reviews under CSM v4 | Established |
| [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf), paras 5 to 7 | How a DCC certificate satisfies DEFCON 658 | Established |
| [Cyber Security Model guidance](https://www.gov.uk/guidance/cyber-security-model) | The current process, the assessment tool and Cyber Improvement Plans | Established, and it changes. Last rewritten 10 December 2026 |
| [DCPP Industry Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide) (June 2018) | The original mechanics: who "the Authority" is, flow-down, risk acceptance | Established for 2018. Legacy now, but still the clearest explanation of the roles |

The text of DEFCON 658 itself sits in MOD's commercial toolkit rather than on gov.uk. Read the edition quoted in your contract, not a summary of it, including this one.

## Think of it like this

You are having an extension built. There is a contract with the builder, with standard clauses everybody signs. Those are the DEFCONs. One clause says the work must meet building regulations; that's DEFCON 658 pointing at Def Stan 05-138. Building control decides which regulations apply to this job, based on what you're building; that's the Risk Assessment, and its answer is the Cyber Risk Profile. And then there's a separate letter from you about the one wall that has to be soundproof, because your neighbour plays the drums. That's the Security Aspects Letter. It's about this job, this wall, this drummer.

The builder's trade certificate (DCC) tells you they can meet building regulations at a given level. It says nothing about the soundproof wall. And building control's view of the job doesn't change because you've written a letter about the drums.

## The phrasebook

### The process words

| MOD term | Plain security meaning | What it obliges you to do | Source |
|---|---|---|---|
| Cyber Security Model (CSM) | MOD's process for deciding how much organisational security a supplier needs for a contract, and checking they have it | Nothing on its own. It's the machinery the other terms sit in | [CSM guidance](https://www.gov.uk/guidance/cyber-security-model) |
| Risk Assessment (RA) | The buyer's assessment of the contract, done in MOD's online tool. A questionnaire about the contract, not about you | Nothing. The buyer completes it. You only see its result | [Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide), para 10 |
| Risk Assessment Reference (RAR) | The unique ID for that assessment | Quote it when you respond. Ask for a CSM v4 RAR if you only have an older one | [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), para 9 |
| Cyber Risk Profile (CRP) | The control level the contract needs: Level 0 to Level 3 under issue 4 | Meet the controls for that level, evidenced by DCC at that level or higher, or agree a plan | [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clause 2 |
| Supplier Assurance Questionnaire (SAQ) | Your self-declared response to the profile | Complete it in the tool, and review it on the contract anniversary | [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), paras 7 and 8 |
| Supplier Cyber Protection Service Assessment Tool (SCPS-AT) | The online tool where RAs and SAQs live. The 2018 guide calls its predecessor Octavian | Register, and keep the account owned by a role rather than a person who might leave | [CSM guidance](https://www.gov.uk/guidance/cyber-security-model) |
| Cyber Improvement Plan (CIP) | An agreed, dated plan to reach the required DCC level. Older documents call it a Cyber Implementation Plan | Propose one if you can't meet the level at contract start. Acceptance is at the buyer's discretion | [CSM guidance](https://www.gov.uk/guidance/cyber-security-model) |
| Defence Cyber Certification (DCC) | Independent certification that the organisation meets the 05-138 controls at a level | Hold it at the highest level any of your contracts needs | [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 2.3 |

At the time of writing, MOD's guidance says the supplier responses in the tool have been cut right down, because DCC is now the main assurance mechanism. The SAQ hasn't vanished, but it is shrinking into a place to point at your certificate. Check the current position before you rely on this.

### The contract words

| MOD term | Plain security meaning | What it obliges you to do | Source |
|---|---|---|---|
| DEFCON | A Defence Condition: a numbered standard contract clause | Whatever the clause says, for the edition quoted | [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 17 onwards |
| DEFCON 658 (Cyber) | The clause that brings in Def Stan 05-138 and the CSM | Comply with 05-138 at the stated profile, and flow DEFCON 658 down to your own suppliers. Report cyber incidents | [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 20; [Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide), para 41 |
| DEFCON 660 (OFFICIAL-SENSITIVE security requirements) | Handling rules for OFFICIAL and OFFICIAL-SENSITIVE material | Protect the material as the conditions describe, and flow them down | [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 18 and Annex B |
| DEFCON 531 (Disclosure of information) | Confidentiality, both ways | Keep MOD material confidential and make sure staff know before they see it | Same, para 19 |
| DEFCON 659A (Security measures) | The clause for SECRET and above | Comply with the government security standard. Outside this book | Same, para 21 |
| Security Aspects Letter (SAL) | A letter listing which aspects of this contract are classified, and at what level | Read it, query anything unclear, sign an acknowledgement before work starts, and flow it down as your own SAL to subcontractors | Same, paras 3 to 11 |
| Security Grading Guide (SGG) | A longer, itemised version of the SAL's classification list, used on bigger programmes | As for the SAL | Same, para 13 |
| Delivery Team | The MOD team running the contract. Your first port of call for anything the ISNs don't answer | Ask them for the RAR, the reasoning, and SAL clarifications | Every ISN's closing paragraphs |

### The people words

| MOD term | Plain meaning | Why it matters to you |
|---|---|---|
| The Authority | Whoever places the contract and sets its profile. For a prime contract, MOD. For a subcontract, the prime | If you are a subcontractor, your prime runs the Risk Assessment and sets your level, not MOD. The 2018 guide says so in footnote 6, at para 12a; [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf) para 2 says the same about SALs |
| Contracting Authority (CA) | The same idea in the SAL world | A prime subcontracting classified work issues its own SAL to you |
| Certification Body (CB) | The firm, licensed by IASME, that assesses you for DCC | [Chapter 6](06-who-assesses-you.md) |
| Facility Security Controller | The named security contact at a firm holding Facility Security Clearance | Gets a copy of the SAL. Most small suppliers don't have one, and that's normal |

### The scope words

These four are short and easy to skim past. Don't. They decide the size of your assessment.

| MOD term | What it means in issue 4 | What it used to mean | Source |
|---|---|---|---|
| Functions | Business activities essential to keep operating, plus those that deliver contracted outputs | Not used. Issue 3 talked about the contract | [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clause 2.6 |
| Data | Any data the supplier generates, handles, stores or processes to carry out its Functions, whoever owns it | MOD Identifiable Information (MODII): information that could identify an MOD capability, activity or person | Same, clause 2.7; [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 2.7 |
| Business-critical operations | Activities, systems, assets and processes whose loss would materially hurt your ability to operate. You decide and justify what they are | Not used | [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 1.4 |
| Whole of organisation | Business-critical operations across the supplier as a single legal entity | The systems that touched MODII | Same, para 1.4 |

Read "Data" again. Any data, irrespective of ownership. That one definition is most of the difference between issue 3 and issue 4, and [Chapter 5](05-issue-3-to-issue-4.md) unpacks it.

## The two that get confused

The Cyber Risk Profile and the Security Aspects Letter both describe the sensitivity of a contract. They answer different questions, come from different processes and are assured in different ways.

| | Cyber Risk Profile | Security Aspects Letter |
|---|---|---|
| Question it answers | How good does this supplier's organisational security need to be? | Which parts of this job are classified, and how must they be handled? |
| Who produces it | The buyer, through the CSM Risk Assessment | The Contracting Authority, by hand |
| What it's about | The supplier organisation | The contract's information and assets |
| Brought in by | DEFCON 658 | DEFCON 660 (and 659A above OFFICIAL-SENSITIVE) |
| Proved by | DCC at that level or higher, or an agreed CIP | Your handling of the material, under the contract's security conditions |
| Reviewed | Each contract anniversary, or when the requirement changes | At least annually and at every contract amendment |

Sources: [Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide), paras 10 and 19; [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), paras 3 to 8 and 18. All established.

They do touch. Def Stan 05-138 issue 4 clause 1.4 says its controls are a minimum and a contract may ask for more, "such as where specified within a Security Aspects Letter". So a SAL can add to what you must do. What it doesn't do is change your level. A SAL full of OFFICIAL-SENSITIVE aspects doesn't make a Level 1 contract a Level 2 one, and a DCC certificate doesn't discharge a SAL.

> **Myth: "We've got DCC, so the SAL is covered."** DCC assures your organisation against 05-138. The SAL is about how you handle specific classified material on one contract. ISN 2026/01 Annex A para 1.7 says plainly that 05-138 doesn't replace requirements for system security, operational technology or classified data, which are set separately, for example in a SAL. Different question, different evidence.

## The marking on the letter itself

A SAL grades the aspects of the contract. The letter also carries a marking of its own, and the two needn't match. A letter marked OFFICIAL can tell you that a drawing is OFFICIAL-SENSITIVE.

In my experience, most SALs arrive at OFFICIAL. Some arrive at OFFICIAL-SENSITIVE, and then you need particular controls in place just to read the thing that tells you which controls you need. Under [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf) Annex B, that means storage under lock and key (para 11), normally encrypted transmission (para 20) and encrypted portable devices (para 27). (Those paragraphs are established. How often it happens is the author's experience, not a published figure.)

What tends to follow is that the security team extracts and paraphrases, so that the people doing the work have something they can open. It happens, and it's a poor substitute for the letter. A paraphrase can lose the detail that mattered. It also doesn't lower the classification: under the [Government Security Classifications Policy](https://www.gov.uk/government/publications/government-security-classifications/government-security-classifications-policy-html), para 37, only the information creator's organisation can do that. If your summary still gives away the sensitive part, treat it as OFFICIAL-SENSITIVE.

The guidance pulls both ways. ISN 2026/04 para 6 says a SAL should be graded on what it contains or can reveal, and kept "at the lowest level possible" so that the people who need it can use it. The same paragraph says a detailed breakdown would typically be OFFICIAL-SENSITIVE, because a list of everything sensitive about a contract is useful to an adversary. (Established.)

My view is that most SALs are metadata. They say "here's what we need you to protect, and how we expect you to protect it", and that can generally sit at OFFICIAL. I wouldn't die in a ditch over it, and the marking on the letter wins until its owner changes it. So ask. Quote para 6, and ask the Contracting Authority for a version at OFFICIAL, with any detail that really is sensitive in a separate annex. (Author's view. Para 6 suggests a separate annex only for material above OFFICIAL-SENSITIVE; using one here is the same idea a tier down.)

## What you actually do

```mermaid
flowchart TB
    accDescr: Decision flow for a new tender or contract pack. If DEFCON 658 is quoted, find the RAR and Cyber Risk Profile. If the profile is old, ask the Authority for a v4 RAR. If you hold DCC at that level or higher, cite the certificate; if not, propose a Cyber Improvement Plan. Separately, if a Security Aspects Letter is attached, map each aspect to where it will live, query it, then sign the acknowledgement. If there is no SAL but there is OFFICIAL material, follow the contract's security conditions.
    ITT["Tender or contract pack arrives"]
    ITT --> D658{"DEFCON 658<br/>quoted?"}
    D658 -- yes --> RAR["Find the RAR and the<br/>Cyber Risk Profile"]
    RAR --> V4{"CSM v4 level<br/>(0 to 3)?"}
    V4 -- "no, old profile" --> ASK["Ask the Authority<br/>for a v4 RAR"]
    V4 -- yes --> CERT{"DCC at that<br/>level or higher?"}
    CERT -- yes --> CITE["Cite the certificate"]
    CERT -- no --> CIP["Propose a CIP"]
    ITT --> SAL{"SAL<br/>attached?"}
    SAL -- yes --> READ["Read it, map each aspect<br/>to where it will live"]
    READ --> SIGN["Query, then sign the<br/>acknowledgement"]
    SAL -- "no, but OFFICIAL material" --> COND["Follow the security<br/>conditions in the contract"]
```

**1. Find the four lines.** In every new pack, find the DEFCON 658 reference and its edition, the RAR, the stated Cyber Risk Profile and any SAL. Put them in the assurance register from [Chapter 1](01-why-dcc-exists.md).

**2. Check the profile is an issue 4 level.** If it says Very Low, Low, Moderate or High, it's an issue 3 profile. Ask the Authority for a CSM v4 RAR. Don't translate it yourself; the scales don't line up ([Chapter 5](05-issue-3-to-issue-4.md)).

**3. Work out who the Authority is.** If you're a subcontractor, it's your prime. Your questions about the level go to them, not to MOD.

**4. Read the SAL as a data-flow exercise.** For each classified aspect, write down where it will be created, stored, processed and sent in your estate. This is the step that finds surprises. It's also the part of the SAL that a security lead adds value to; anybody can sign it.

**5. Query anything unclear before you sign.** ISN 2026/04 para 11 says a supplier may query any classification and that doing so "will in no way prejudice their interests". Take them at their word.

**6. Answer the DEFCON 658 requirement with the certificate.** Under [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf) paras 5 to 7, a current DCC certificate at an equal or higher level is to be accepted. If you don't have one, a CIP is the route, and the buyer decides whether to accept it.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Contract security summary | One line per contract: DEFCON 658 edition, RAR, profile, SAL yes or no, Authority | Assurance register, Chapter 3 |
| SAL data-flow map | Each classified aspect and every place it lives in your estate | Scoping in Chapter 7, handling procedures |
| SAL query log | Questions raised with the Authority, and their answers | Contract file, renewal |
| Signed SAL acknowledgements | One per contract, before work starts | Contract file |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Profiles | Every DEFCON 658 contract has a CSM v4 level and RAR on file | "It's Moderate, I think. Whatever that is now" |
| The Authority | You know, for each contract, who sets your level | Asking MOD about a prime's subcontract |
| SAL | Mapped to systems; queries raised; acknowledged before work | Signed by whoever opened the post |
| Vocabulary | Your bid team uses "level" for the CRP and "classification" for the SAL, and never swaps them | "It's OFFICIAL-SENSITIVE, so it's Level 2" |

## The trap

The commonest trap is reading the classification as the level. A pack says OFFICIAL-SENSITIVE all over it, and someone concludes the firm needs Level 2, or Level 3, to be safe. The level comes from the Risk Assessment, which weighs more than classification. A contract with modest OFFICIAL-SENSITIVE content can sit at Level 1. [Secure by Design, Chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/05-supply-chain/) makes the same point, and [Chapter 3](03-how-the-level-is-set.md) explains how the level is set.

The second is the orphaned SAL. It arrives in the tender pack, addressed to whoever was named on the bid. They sign it, file it and move on. Nobody maps it to the estate. A year later, the contract is amended and the SAL is up-issued, and the new one goes to the same person, who has since left. Under ISN 2026/04 para 7 the acknowledgement is a precondition of starting work. Under para 8 it's a contract document. It deserves an owner.

The third is assuming MOD is always on the other end. A subcontractor waits for MOD to tell them their level. MOD never will. The prime is the Authority, and the prime may simply have copied its own level down the chain without running a fresh Risk Assessment. The 2018 guide (para 26) is explicit that a High prime contract doesn't make the subcontract High. That logic still holds under issue 4.

## For bid managers

Four lines in the pack carry the security obligation: DEFCON 658, the RAR, the Cyber Risk Profile, and the SAL. Find them on day one and send them to your security lead, together. If the profile is an old-style word rather than a number from 0 to 3, ask the buyer for the current one before you write a word of the response.

Two phrases to stop using. "We are compliant with the SAL" says nothing; say how the classified aspects will be handled and where. "We meet OFFICIAL-SENSITIVE requirements" confuses classification with level; state your DCC level and its date instead. [Chapter 15](15-measurable-not-bland.md) has more.

## A note on frameworks

05-138 issue 4 is the framework of record, and the only one DEFCON 658 points at. The four objectives it uses (managing security risk, protecting against cyber attack, detecting cyber security events, minimising the impact of incidents) will look familiar to anyone who knows the NCSC Cyber Assessment Framework, and [Chapter 4](04-def-stan-05-138-issue-4.md) shows why. The SAL world runs on a different rulebook altogether, the government security standard, which this book leaves to the Contracting Authority. NIST SP 800-171 and the CIS Controls have nothing to say about either; they come in later as mapped references.

## Aces High corner

> **Notional example.** Aces High Precision, its customers, its horse and its machine tools are fictional. No real prime was harmed in the making of this tender.

A prime sends Aces High an invitation to tender for the next batch of titanium fetlock joints for the Mk 2 Mechanical Pony. Bethan, still holding the assurance register from Chapter 1, does steps 1 to 4.

| Line | What the pack says | Translation |
|---|---|---|
| DEFCON 658 | Quoted, current edition | Def Stan 05-138 issue 4 applies |
| RAR | A reference from 2023 | A CSM v3 assessment. Ask for a v4 one |
| Cyber Risk Profile | "Moderate" | An issue 3 profile. Meaningless under issue 4 until reassessed |
| Authority | The prime | Bethan's questions go to the prime's supply chain team, not MOD |
| SAL | Attached. One aspect: "Fetlock joint geometry and tolerances: OFFICIAL-SENSITIVE" | Read on |

The prime comes back within a week with a v4 RAR at Level 2. That bit is routine.

Step 4 is where it gets interesting. Bethan asks where the fetlock geometry and tolerances live. The drawings sit in the AWS customer portal, which everybody expected. They are also in Google Drive, in a folder called "Pony stuff FINAL (2)". And they are in the CNC programs, because a CNC program is, among other things, a very precise list of the part's geometry and tolerances.

![Line drawing of Dai: a boxy CNC machine with a nameplate, a cobweb in one corner and a USB stick on top. His old monitor wears a sticky note that says "DO NOT REBOOT".](assets/art/dai.svg){ .dcc-spot }

The CNC programs for the fetlock joints run on Dai, the Windows XP machine that hasn't been rebooted since 2014. They're loaded onto him by USB stick from a shared PC on the shop floor.

So the most sensitive aspect of the contract, by the Contracting Authority's own grading, lives on an unsupported operating system, arrives by removable media and sits on a factory network with no multi-factor authentication. None of the previous SAQs mentioned it, because none of them asked about the factory. The SAL made Bethan ask, because it was about the information rather than the systems.

Two other findings, less dramatic. The previous contract's SAL had been signed by a bid manager who left in 2024; nobody had seen the up-issued version since. And the shared PC that loads Dai was also, it turned out, the PC everybody used to check the canteen menu.

Bethan raises a query with the prime: does the classification extend to the CNC programs? ISN 2026/04 para 14 says a SAL should identify components "in as much detail as possible", because classified information can be revealed in more than one form. The prime says yes. Dai has just become the most important machine in the building, and the one that worries her most.

## Checkpoint

- For every DEFCON 658 contract, do you know the RAR, the CSM v4 level and who the Authority is?
- Have you asked for a v4 RAR wherever you only hold an old profile?
- Does each SAL have an owner, a data-flow map and a signed acknowledgement?
- Can your bid team explain the difference between a Cyber Risk Profile and a classification?
- Do you know which of your systems hold material that a SAL grades OFFICIAL-SENSITIVE, including ones nobody calls "IT"?

If yes, you can read a tender pack and know what it's asking. Next: [how the level is set](03-how-the-level-is-set.md), and what you can do if you think it's wrong.
