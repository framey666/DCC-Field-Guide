> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Glossary, or the phrasebook at the back

Defence cyber has more acronyms than controls, and it has 148 controls. This page is for the moment you meet one of them cold: in a tender, in a call with your certification body, or halfway through Part 3 with nobody to ask.

Each entry gives a short, plain meaning, the chapter that explains it properly, and a public source. Where a MOD term obliges you to do something, the entry says what. [Chapter 2](02-translating-mod-language.md) shows how the main ones fit together.

The definitions are established, from the source linked, unless an entry says otherwise. Where an entry is the author's view or shorthand used in this book, it says so. Sources change. At the time of writing, these are current. Check the source before you rely on one.

## If you've come straight here from a bid

Ten terms carry most of the weight in a security section of a defence tender. Learn these and the rest can wait.

| Term | In one line |
|---|---|
| [DEFCON 658](#defcon-658) | The contract clause that says "meet Def Stan 05-138 at this level" |
| [Cyber Risk Profile](#cyber-risk-profile-crp) | The level the contract needs, from Level 0 to Level 3 |
| [Risk Assessment Reference](#risk-assessment-reference-rar) | The ID of the buyer's assessment that set that level |
| [DCC](#defence-cyber-certification-dcc) | The certificate that proves you meet that level, or a higher one |
| [Cyber Improvement Plan](#cyber-improvement-plan-cip) | A dated plan to get there, if you're not there yet |
| [Security Aspects Letter](#security-aspects-letter-sal) | A separate letter about which parts of this contract are classified |
| [OFFICIAL-SENSITIVE](#official-sensitive-os) | The marking for OFFICIAL material that needs extra care |
| [The Authority](#the-authority) | Whoever sets your level. For a subcontract, that's the prime, not MOD |
| [Cyber Essentials Plus](#cyber-essentials-and-cyber-essentials-plus-ce-ce) | The tested Cyber Essentials certificate, required from Level 2 |
| [Order of precedence](#order-of-precedence) | The contract clause that decides which document wins in a conflict |

## How the words fit together

```mermaid
flowchart LR
    accDescr: How the terms connect. A contract's DEFCONs include DEFCON 658 and DEFCON 660. DEFCON 658 leads to a Risk Assessment, which gives a RAR and a Cyber Risk Profile of Level 0 to 3. That calls for a DCC certificate at that level or higher, issued by a Certification Body licensed by IASME, or, if not yet held, a Cyber Improvement Plan. DEFCON 660 leads to the Security Aspects Letter, which governs handling of the classified material.
    C["Contract<br/>(DEFCONs)"] --> D658["DEFCON 658"]
    C --> D660["DEFCON 660"]
    D658 --> RA["Risk Assessment<br/>gives a RAR"]
    RA --> CRP["Cyber Risk Profile<br/>Level 0 to 3"]
    CRP --> DCC["DCC certificate<br/>at that level or higher"]
    CRP -. "not yet" .-> CIP["Cyber Improvement Plan"]
    DCC --- CB["Certification Body<br/>licensed by IASME"]
    D660 --> SAL["Security Aspects<br/>Letter (SAL)"]
    SAL --> H["Handling the<br/>classified material"]
```

Two strands, and they don't swap. The top route is about your organisation and is proved by DCC. The bottom route is about this contract's classified material and is proved by how you handle it. A certificate doesn't discharge a SAL, and a SAL doesn't change your level ([Chapter 2](02-translating-mod-language.md)).

## A to Z

### 05-138

See [Def Stan 05-138](#def-stan-05-138).

### Annual attestation

A signed statement at the end of years one and two of a DCC certificate, confirming you still meet the controls and the scope hasn't changed significantly. Miss it, or sign it untruthfully, and the certificate is at risk. Explained in [Chapter 12](12-keeping-it.md). Source: [DCC Process Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Process-Guide.pdf).

### Assessment Submission Record (ASR)

The return you submit for a DCC assessment: your answer, context and evidence reference for every control. The evidence stays on your systems; the ASR points to it. [Chapter 8](08-building-the-evidence-pack.md). Source: [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf).

### Assurance register

This book's name for a one-line-per-contract list of what each contract asks for: DEFCON 658 edition, RAR, level, SAL and Authority. Not an official term; a habit the book recommends. [Chapter 1](01-why-dcc-exists.md), [Chapter 2](02-translating-mod-language.md).

### The Authority

Whoever places the contract and sets its Cyber Risk Profile. For a prime contract that's MOD. For a subcontract it's the prime, who runs the Risk Assessment. If you're a subcontractor, your questions about the level go to your prime, not to MOD. [Chapter 2](02-translating-mod-language.md). Source: [DCPP Industry Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide), footnote 6 at para 12a (2018, legacy but still the clearest on roles).

### Business-critical operations

The activities, systems, assets and processes whose loss would materially hurt your ability to operate. You decide what they are and justify it. Under issue 4 they define the scope of your assessment. [Chapter 7](07-scoping.md). Source: [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 1.4.

### CAF (Cyber Assessment Framework)

The NCSC's outcome-based framework. Def Stan 05-138 issue 4 follows its four objectives and most of its principles, with physical and personnel security added. That lineage is the author's observation; the standard doesn't state it. [Chapter 4](04-def-stan-05-138-issue-4.md). Source: [NCSC CAF](https://www.ncsc.gov.uk/collection/cyber-assessment-framework).

### Canonical technical control set

Author's view, and this book's term: the three-layer stack that turns 05-138 into settings. 05-138 issue 4 on top, a middle layer (NIST SP 800-171 or the CIS Controls) in the middle, and platform baselines such as CIS Benchmarks underneath. [Chapter 22](22-building-the-canonical-technical-control-set.md).

### Capability assurance

See [Organisational assurance and capability assurance](#organisational-assurance-and-capability-assurance).

### Certification Body (CB)

The firm, licensed by IASME, that assesses you for DCC. It can explain the scheme and check your scope. It can't implement controls, write answers or prepare evidence it then assesses. [Chapter 6](06-who-assesses-you.md). Source: [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf); [find a CB](https://iasme.co.uk/defence-cyber-certification/defence-cyber-certification/find-a-certification-body/).

### CIS Benchmarks

Configuration guides for specific products, from the Center for Internet Security. Not the same thing as the CIS Controls, although the Controls point to them. [Chapter 22](22-building-the-canonical-technical-control-set.md).

### CIS Controls

A threat-ranked set of 18 controls and 153 safeguards, sized in three Implementation Groups (IG1 to IG3). One of two middle-layer options this book maps to 05-138. A mapped reference, not a framework of record, and not in MOD's mapping document. [Chapter 19](19-one-framework-of-record.md), [Chapter 22](22-building-the-canonical-technical-control-set.md). Source: [CIS Controls v8](https://www.cisecurity.org/insights/blog/18-is-the-new-20-cis-controls-v8-is-here).

### CMMC (Cybersecurity Maturity Model Certification)

The US Department of Defense's supplier certification. It reaches UK firms through US subcontracts that handle CUI. At the time of writing, CMMC Level 2 assesses NIST SP 800-171 Rev 2, not Rev 3. [Chapter 21](21-if-you-want-nist-use-800-171.md). Source: [DoD CMMC FAQ](https://dowcio.war.gov/Portals/0/Documents/CMMC/FAQsv6.pdf).

### Commitment register

This book's name for the list of every security promise made in a bid, each with an owner, evidence and due date, kept by security after award. Not an official term. [Chapter 17](17-the-handover.md).

### Compensating control

A different control that meets the intent of one you can't apply, such as segmenting an unpatchable machine. Whether it scores as met is the assessor's judgement. At Level 3 a partial score fails. [Chapter 9](09-assessment-day.md). Source: [DCC Scoping Guidance](https://iasme.co.uk/defence-cyber-certification/DCC-Scoping-Guidance.pdf).

### Conflict of interest statement

A declaration, from Level 1 up, of any earlier work a CB or assessor did for you that touches what they're assessing. A conflict doesn't always rule a CB out, but it has to be declared and managed. [Chapter 6](06-who-assesses-you.md). Source: [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf).

### Contracting Authority (CA)

The SAL world's name for the Authority. A prime that subcontracts classified work issues its own SAL to you. [Chapter 2](02-translating-mod-language.md). Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 2.

### Control ID

The four-digit number of a 05-138 control. The first digit is the objective (0 for Cyber Essentials, then 1 to 4 for the CAF objectives); the next digits give the principle and control. "B2" in assessor shorthand means the 22xx rows. [Chapter 4](04-def-stan-05-138-issue-4.md). Source: [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), Table 1.

### CUI (Controlled Unclassified Information)

A US category of sensitive unclassified information. NIST SP 800-171 exists to protect it, and CMMC enforces that. No direct UK equivalent. [Chapter 21](21-if-you-want-nist-use-800-171.md). Source: [NIST SP 800-171 Rev 3](https://csrc.nist.gov/pubs/sp/800/171/r3/final).

### Cyber Essentials and Cyber Essentials Plus (CE, CE+)

The UK government's baseline technical scheme. Cyber Essentials is self-assessed; Plus adds independent testing. In 05-138 they are controls 0001 and 0002. You need Cyber Essentials at every DCC level and Plus at Levels 2 and 3, kept current for the life of the certificate. [Chapter 4](04-def-stan-05-138-issue-4.md), [Chapter 12](12-keeping-it.md). Source: [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf).

### Cyber Improvement Plan (CIP)

An agreed, dated plan to reach the required DCC level when you don't hold it at contract start. Propose one if you can't meet the level at contract start. The buyer decides whether to accept it. The MOD's template for CSM v4 records levels and dates, not individual gaps. Older documents call it a Cyber Implementation Plan. [Chapter 2](02-translating-mod-language.md), [Chapter 3](03-how-the-level-is-set.md), [Chapter 16](16-choosing-the-level.md). Source: [Cyber Security Model guidance](https://www.gov.uk/guidance/cyber-security-model), [CIP template](https://www.gov.uk/government/publications/cyber-improvement-plan-cip).

### Cyber Risk Profile (CRP)

The level of organisational security a contract needs: Level 0, 1, 2 or 3 under issue 4. Set by the buyer's Risk Assessment, not chosen by you. You meet the controls for that level, evidenced by DCC at that level or higher, or you agree a plan. Issue 3 used Very Low to High; those names are legacy and don't convert. [Chapter 3](03-how-the-level-is-set.md). Source: [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clause 2.

### Cyber Security Model (CSM)

MOD's process for deciding how much organisational security a supplier needs for a contract, and checking it. It asks nothing of you on its own; it's the machinery the other terms sit in. Version 4 has applied since 3 December 2025. [Chapter 2](02-translating-mod-language.md), and [Secure by Design chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/) for the background. Source: [CSM guidance](https://www.gov.uk/guidance/cyber-security-model); [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf).

### Data (issue 4 meaning)

Any data you generate, handle, store or process to carry out your Functions, whoever owns it. This replaced issue 3's narrower MODII, and it is most of the reason issue 4 scopes are bigger. [Chapter 5](05-issue-3-to-issue-4.md). Source: [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clause 2.7; [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 2.7.

### Def Stan 05-138

Defence Standard 05-138, *Cyber Security for Defence Suppliers*. Issue 4 (May 2024) is the standard DCC assesses against: 148 controls across four levels. It is this book's single framework of record. Issue 3 appears only as legacy. [Chapter 4](04-def-stan-05-138-issue-4.md), [Chapter 5](05-issue-3-to-issue-4.md). Source: [Def Stan 05-138 issue 4 on gov.uk](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4).

### Defence Cyber Certification (DCC)

Independent certification that an organisation meets the 05-138 issue 4 controls at a given level. Run by IASME for MOD, assessed by licensed CBs, valid for three years with annual attestations. Hold it at the highest level any of your contracts needs ([ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 2.3). A current certificate at an equal or higher level must be accepted as meeting DEFCON 658. [Chapter 1](01-why-dcc-exists.md), [Chapter 6](06-who-assesses-you.md). Source: [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89); [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf).

### DEFCON

A Defence Condition: a numbered standard MOD contract clause. Read the edition quoted in your contract. [Chapter 2](02-translating-mod-language.md). Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 17 onwards.

### DEFCON 531

Disclosure of information: confidentiality, both ways. Keep MOD material confidential, and make sure staff know that before they see it. Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 19.

### DEFCON 658

The cyber clause. It brings in Def Stan 05-138 and the CSM, requires you to meet the stated Cyber Risk Profile, report cyber incidents, and flow the clause down to your own suppliers. A DCC certificate assures the controls; it doesn't check your flow-down. [Chapter 2](02-translating-mod-language.md), [Chapter 11](11-flowing-down-to-subcontractors.md). Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 20; [Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide), para 41.

### DEFCON 659A

Security measures for SECRET and above. It asks you to comply with the government security standard. Outside this book. Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 21.

### DEFCON 660

Handling rules for OFFICIAL and OFFICIAL-SENSITIVE material, usually alongside a SAL. Protect the material as the conditions describe, and flow them down. [Chapter 2](02-translating-mod-language.md). Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 18 and Annex B.

### Delivery Team

The MOD team running a contract. Your first port of call for the RAR, the reasoning behind a level, or SAL questions. Source: the closing paragraphs of any [ISN](https://www.gov.uk/government/publications/industry-security-notices-isns).

### Deviation register

This book's name for the list of baseline settings you've chosen not to apply, one line each, with the reason and who accepted it. Not an official term. [Chapter 22](22-building-the-canonical-technical-control-set.md).

### Evidence pack

The documents, records and screenshots behind your ASR, hosted by you, sealed with a SHA-256 hash at submission and kept unchanged for three and a half years. [Chapter 8](08-building-the-evidence-pack.md). Source: [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf).

### Exception register

This book's name for the list of platforms that have no usable baseline at all, such as an unsupported machine controller, with the compensating controls that stand in for one. Not an official term. [Chapter 22](22-building-the-canonical-technical-control-set.md).

### Expected Evidence

The note under each question in IASME's Applicant Guide saying what the assessor will want to see. The best first draft of your evidence list. [Chapter 8](08-building-the-evidence-pack.md). Source: [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf).

### Facility Security Controller

The named security contact at a firm holding Facility Security Clearance, who gets a copy of the SAL. Most small suppliers don't have one, and that's normal (author's view). Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf).

### Flow-down

Passing contract security obligations, including DEFCON 658 and your own SAL, on to your subcontractors at the level their work needs. [Chapter 11](11-flowing-down-to-subcontractors.md). Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf).

### Framework of record

Author's view, and this book's term: the one framework you think and register in, with everything else mapped to it once. For a UK defence supplier, the book argues that has to be Def Stan 05-138 issue 4. [Chapter 19](19-one-framework-of-record.md).

### Functions (issue 4 meaning)

The business activities you need to keep operating, plus those that deliver contracted outputs. With Data, they set the issue 4 scope. [Chapter 7](07-scoping.md). Source: [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clause 2.6.

### Gap register

This book's name for the list of controls you don't yet meet at your target level, each with an owner and a plan. Not an official term. [Chapter 5](05-issue-3-to-issue-4.md), [Chapter 10](10-the-last-mile-to-level-3.md).

### Hybrid assessment

A single DCC assessment covering two levels at once. At the time of writing, it is the only route to Level 3: a combined Level 2 and 3 assessment of 145 controls. Meet the Level 3 bar and you get Level 3; miss it but meet Level 2 and you get Level 2. [Chapter 6](06-who-assesses-you.md), [Chapter 10](10-the-last-mile-to-level-3.md). Source: [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf).

### IASME

The company that runs the DCC scheme for MOD, licenses the CBs and publishes the process, applicant and scoping guides. It also runs Cyber Essentials. [Chapter 6](06-who-assesses-you.md). Source: [IASME DCC pages](https://iasme.co.uk/defence-cyber-certification/help-resources/).

### IEC 62443

The international series of standards for industrial automation and control systems, built around zones and conduits. It may apply on a factory floor. In this book it is a passing reference only: not a middle-layer option, and its security levels are not DCC levels. [Chapter 22](22-building-the-canonical-technical-control-set.md). Source: [IEC 62443 background (IEC)](https://syc-se.iec.ch/deliveries/cybersecurity-guidelines/security-standards-and-best-practices/iec-62443/).

### Industry Security Notice (ISN)

A numbered MOD notice to industry, such as ISN 2026/04. ISNs are how MOD changes or clarifies supplier security rules between issues of a standard, so check for new ones before you rely on old ones. [Chapter 2](02-translating-mod-language.md). Source: [gov.uk ISN collection](https://www.gov.uk/government/publications/industry-security-notices-isns).

### Invitation to tender (ITT)

The buyer's request for bids: the documents that set out what is wanted, the contract terms, the SAL and the required DCC level, and how responses will be marked. Read it with the marking scheme open beside it. [Chapter 2](02-translating-mod-language.md), [Chapter 13](13-the-hierarchy-of-requirements.md).

### ISO/IEC 27001

The international standard for an information security management system. Certificates cover a stated scope, which is often narrower than a DCC scope. MOD's mapping document maps it to 05-138, so its evidence can be reused where the scopes overlap. [Chapter 5](05-issue-3-to-issue-4.md). Source: [MOD mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4).

### Levels 0 to 3

The four DCC levels under issue 4, each a fixed list of controls in Table 1. Not every level contains all of the one below: a few controls are swapped for stronger versions. [Chapter 3](03-how-the-level-is-set.md), [Chapter 4](04-def-stan-05-138-issue-4.md). Source: [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clause 2 and Table 1.

| Level | Name in the standard | Controls | Pass mark ([Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf)) |
|---|---|---|---|
| Level 0 | Basic | 3 | Every control fully met |
| Level 1 | Foundational | 101 | 80% of the points in each objective, no control at zero |
| Level 2 | Advanced | 139 | 80% of the points in each objective, no control at zero |
| Level 3 | Expert | 144 | Every control fully met |

MOD asked all suppliers to reach at least Level 0 by 31 December 2026 ([Defence Digital blog, May 2026](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/)). That is a request, not, on its own, a contract term (assumption: [Chapter 3](03-how-the-level-is-set.md)). In this book's shorthand (author's view), Level 2 is the wall and Level 3 is the cliff edge ([Chapter 10](10-the-last-mile-to-level-3.md)).

### Mapping document

MOD's spreadsheet mapping each 05-138 issue 4 control to other frameworks, including the CAF, NIST SP 800-171 Rev 3, ISO/IEC 27001 and Cyber Essentials. It has no CIS Controls column, one control at the wrong level and two IDs without their leading zeros, so count before you trust it. [Chapter 5](05-issue-3-to-issue-4.md), [Chapter 19](19-one-framework-of-record.md). Source: [MOD mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4).

### Mapped reference

This book's phrase for another framework, such as NIST SP 800-171 or the CIS Controls, that you map to 05-138 and use for ideas or evidence, without adopting it as the framework of record. [Chapter 19](19-one-framework-of-record.md).

### Marking scheme

The part of an ITT that says how bids are scored. It tells you whether cyber is a pass-or-fail gateway or a scored question, and how much each answer is worth. Read it first. [Chapter 16](16-choosing-the-level.md), [Example A](23-example-a-the-lost-bid.md), [Example E](27-example-e-the-winning-bid.md).

### MDR (managed detection and response)

An outsourced service that watches your systems around the clock and acts on alerts. Not a scheme term, but the usual way small and medium suppliers meet Level 3 control 3102 (continuous monitoring). That control doesn't necessarily need a staffed 24x7 SOC. That MDR is the usual route is an assumption. [Chapter 10](10-the-last-mile-to-level-3.md). Source for 3102: [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4); [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf).

### Middle layer

This book's term for the technical framework between 05-138 and your platform baselines, which says how to meet each control in technical terms. The book presents NIST SP 800-171 and the CIS Controls as the two options and doesn't pick between them. Either is a mapped reference, never the framework of record. [Chapter 22](22-building-the-canonical-technical-control-set.md).

### MODII (MOD Identifiable Information)

Issue 3's scoping term: information that could identify an MOD capability, activity or person. Legacy. Issue 4 replaced it with Data and Functions. [Chapter 5](05-issue-3-to-issue-4.md), [Chapter 14](14-issue-3-versus-issue-4-in-a-bid.md).

### NIST SP 800-53

The US federal catalogue of over 1,000 security and privacy controls, used through baselines in SP 800-53B and the risk management process in SP 800-37. Part 4 argues, as the author's view, that "we follow 800-53" says very little on its own. [Chapter 20](20-why-we-follow-800-53-says-nothing.md), [appendix](28-appendix-800-53-crosswalk.md). Source: [NIST SP 800-53B](https://csrc.nist.gov/news/2020/control-baselines-nist-publishes-sp-800-53b).

### NIST SP 800-171

A fixed set of requirements for protecting CUI in non-federal systems. Rev 3 (May 2024) has 97; Rev 2 had 110. One of two middle-layer options this book maps to 05-138, and the one to use where NIST is contractually required. The book doesn't pick between it and the CIS Controls. [Chapter 21](21-if-you-want-nist-use-800-171.md), [Chapter 22](22-building-the-canonical-technical-control-set.md). Source: [NIST SP 800-171 Rev 3](https://csrc.nist.gov/pubs/sp/800/171/r3/final).

### OFFICIAL-SENSITIVE (OS)

OFFICIAL is the lowest tier of UK government classification. The SENSITIVE marking flags OFFICIAL material that needs extra care. You will meet it often in defence supply chain work, though plenty of material is plain OFFICIAL. (Author's view.) It is a handling marking set by the SAL, not a DCC level: "OFFICIAL-SENSITIVE, so Level 2" is a category error. [Chapter 2](02-translating-mod-language.md). Source: [Government Security Classifications](https://www.gov.uk/government/publications/government-security-classifications); [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf).

### Operational technology (OT)

The systems that run physical processes: machine controllers, industrial control systems, building and environmental controls. IASME's Scoping Guide lists it as likely to be in scope, so a factory floor usually is. [Chapter 5](05-issue-3-to-issue-4.md), [Chapter 7](07-scoping.md). Source: [DCC Scoping Guidance](https://iasme.co.uk/defence-cyber-certification/DCC-Scoping-Guidance.pdf).

### Order of precedence

The contract clause that says which document wins when two disagree, and whether your tender response is part of the contract. It varies by contract, so read yours. [Chapter 13](13-the-hierarchy-of-requirements.md).

### Organisational assurance and capability assurance

Organisational assurance asks whether the supplier runs a well-defended, resilient business; DCC is organisational assurance. Capability assurance asks whether the thing being built or delivered is secure, and it still happens contract by contract. Two strands, and one doesn't stand in for the other. [Chapter 1](01-why-dcc-exists.md), [Chapter 18](18-two-strands.md), and [Secure by Design chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/05-supply-chain/).

### Partial (score)

A score of 1 out of 2 on a control: partly met. Survivable at Levels 1 and 2 if the objective still reaches 80% and nothing scores zero. Fatal to Level 3. [Chapter 6](06-who-assesses-you.md), [Chapter 9](09-assessment-day.md). Source: [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf).

### Practical assessment

The second phase of DCC scoring, after the assessor has marked your written answers: normally a remote session where you show the controls working live, plus a site visit if scoping called for one. Controls not reached in the time are marked not met. Level 0 has no practical phase. [Chapter 6](06-who-assesses-you.md). Source: [DCC Process Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Process-Guide.pdf).

### Risk Assessment (RA)

The buyer's questionnaire about a contract, completed in MOD's online tool. It asks nothing of you: the buyer completes it. Its answer is the Cyber Risk Profile, and you see the result, not the workings. [Chapter 2](02-translating-mod-language.md), [Chapter 3](03-how-the-level-is-set.md). Source: [CSM guidance](https://www.gov.uk/guidance/cyber-security-model).

### Risk Assessment Reference (RAR)

The unique ID of a Risk Assessment. Quote it in your response. If you only have one from before CSM v4, ask for a new one. [Chapter 2](02-translating-mod-language.md). Source: [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), para 9.

### Risk Management Framework (RMF)

The US federal process in NIST SP 800-37 that gives SP 800-53 its point: categorise the system by impact under FIPS 199, select a baseline from SP 800-53B, tailor it, then implement, assess, authorise and monitor. Adopting 800-53 without it is the problem [Chapter 20](20-why-we-follow-800-53-says-nothing.md) describes. Source: [NIST SP 800-37 Rev 2](https://csrc.nist.gov/pubs/sp/800/37/r2/final).

### SBOM (software bill of materials)

A machine-readable list of the components inside a piece of software. Not a DCC requirement, but primes increasingly ask for one with product deliveries, which is capability assurance rather than certification. [Chapter 18](18-two-strands.md), [Example E](27-example-e-the-winning-bid.md).

### Scope and scope attestation

The scope is the part of your organisation the DCC assessment covers: under issue 4, your business-critical operations across the single legal entity. A senior person signs a scope attestation; a misleading scope can fail the assessment, or revoke the certificate later, even if every control was met. [Chapter 7](07-scoping.md). Source: [DCC Scoping Guidance](https://iasme.co.uk/defence-cyber-certification/DCC-Scoping-Guidance.pdf).

### SCPS-AT (Supplier Cyber Protection Service Assessment Tool)

MOD's online tool where Risk Assessments and SAQs live. Its predecessor was called Octavian. Register with a role account, not a person who might leave. Source: [CSM guidance](https://www.gov.uk/guidance/cyber-security-model).

### Security Aspects Letter (SAL)

A letter from the Contracting Authority listing which aspects of a contract are classified, and at what level. You read it, query it, sign it before work starts, and flow it down. It can add requirements on top of 05-138, but it doesn't change your DCC level. [Chapter 2](02-translating-mod-language.md), [Chapter 13](13-the-hierarchy-of-requirements.md). Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), paras 3 to 11.

### Security Grading Guide (SGG)

A longer, itemised version of a SAL's classification list, used on bigger programmes. Treat it as you would the SAL. Source: [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 13.

### SOC (Security Operations Centre)

A team, in-house or bought in, that monitors for and responds to security events. Level 3 needs continuous monitoring (3102), which IASME says doesn't necessarily mean a staffed 24x7 SOC. Beware bid library lines promising one you don't have. [Chapter 10](10-the-last-mile-to-level-3.md), [Chapter 13](13-the-hierarchy-of-requirements.md).

### Supplier Assurance Questionnaire (SAQ)

Your self-declared response to a contract's Cyber Risk Profile, completed in SCPS-AT and reviewed on each contract anniversary. At the time of writing, MOD's [CSM guidance](https://www.gov.uk/guidance/cyber-security-model) says supplier responses in the tool have been cut right down, because DCC is now the main assurance. The SAQ is shrinking into a place to point at your certificate. [Chapter 2](02-translating-mod-language.md), [Chapter 14](14-issue-3-versus-issue-4-in-a-bid.md), and [Secure by Design chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/). Source: [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), paras 7 and 8.

### Tailoring

Adjusting a control baseline to the system in front of you: removing controls that answer no risk, adding those your threats call for, and recording why. Part of the RMF for SP 800-53. NIST SP 800-171 is the 800-53B Moderate baseline already tailored by NIST for contractors, which is part of why it suits suppliers who must use NIST. [Chapter 20](20-why-we-follow-800-53-says-nothing.md), [Chapter 21](21-if-you-want-nist-use-800-171.md). Source: [NIST SP 800-53B](https://csrc.nist.gov/news/2020/control-baselines-nist-publishes-sp-800-53b).

### Whole of organisation

Issue 4's scope: business-critical operations across the supplier as a single legal entity. Group certification only where approved. Issue 3's scope was the systems that touched MODII. [Chapter 7](07-scoping.md), [Example D](26-example-d-after-the-takeover.md). Source: [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 1.4.

## Missing a term?

Open an issue on the [GitHub repository](https://github.com/framey666/dcc-field-guide/issues). Public sources only, please.
