> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# DCC field guide: outline

Working outline and open questions. Chapter files live in `chapters/`.

## Premise

A field guide to getting and keeping Defence Cyber Certification (DCC), written from the supplier side. It follows the Secure by Design shape: theory, practice, worked examples.

| Item | Decision |
|---|---|
| Primary reader | Supplier security leads. Peer-to-peer tone, control level, no basics |
| Secondary reader | Bid managers, via a standalone part they can read on their own |
| Baseline | Def Stan 05-138 issue 4 and Cyber Security Model v4. Issue 3 covered as legacy only |
| Worked examples | Fictional Aces High Precision. No employer material |
| Core message | The contract sets the level; evidence wins bids; scope is the hard part |

## Part 1: Theory

1. [Why DCC exists](chapters/01-why-dcc-exists.md). What it replaced, and why self-assessment per contract stopped being enough.
2. [Translating MOD language](chapters/02-translating-mod-language.md). How the terms in a contract fit together, and the two that get confused: the Cyber Risk Profile and the Security Aspects Letter. The phrasebook itself is in the glossary.
3. [How the level is set](chapters/03-how-the-level-is-set.md). The contract's risk profile decides it, not the supplier's ambition.
4. [Def Stan 05-138 issue 4 underneath](chapters/04-def-stan-05-138-issue-4.md). Control structure, and the shift from protecting MOD data to whole-organisation resilience.
5. [Issue 3 to issue 4: how hard is it really?](chapters/05-issue-3-to-issue-4.md) Plain-language migration guide. Controls are the smaller step; scope is the big one. Reuse of ISO 27001 and Cyber Essentials via the MOD mapping. Includes contracts that still name an issue 3 profile: issue 4 stays the record, issue 3 is a second mapping column, one set of evidence.
6. [Who assesses you](chapters/06-who-assesses-you.md). Certification bodies, what they look for, and how a certificate is reused across contracts.

## Part 2: Practice

Each chapter maps requirements to the evidence an assessor accepts, not just the control wording.

7. [Scoping](chapters/07-scoping.md). Draw the boundary first. Includes the parent-company problem: shared HR, payroll, finance, service desk and identity. If the group service desk can reset a defence engineer's password, it is in scope.
8. [Building the evidence pack](chapters/08-building-the-evidence-pack.md). What good looks like, what gets marked down, how to keep it current.
9. [Assessment day](chapters/09-assessment-day.md). Preparation, interviews, sampling, handling findings.
10. [The last mile to Level 3](chapters/10-the-last-mile-to-level-3.md). The hardest controls, why they bite, and the evidence that closes them. Framing line (author's view): "Level 2 is the wall: breadth. Level 3 is the cliff edge: one partial control and you fall back to Level 2, then pay someone to watch at 3 a.m. to stay there." Level 1 to Level 2 adds 41 controls, Cyber Essentials Plus among them, and swaps 3 for stronger versions, a net 38 (101 to 139). Level 2 to Level 3 adds 6 controls and drops 1, a net 5 (139 to 144), but the swap, 3102 for 3101, moves to continuous monitoring, which in practice means a SOC or managed detection service. The cost of Level 3 is ongoing operation, not a one-off build. The pass bar also jumps: Levels 1 and 2 pass at 80 per cent of points per objective with no control scored 0, but Level 3 needs every control fully met, and the only route is a hybrid Level 2 and 3 assessment that falls back to Level 2 if the Level 3 bar is missed ([IASME DCC Applicant Guide v2.2](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf)). Not argued from pass rates, which are not published. Link to Secure by Design chapter 5 for the level table rather than repeating it.
11. [Flowing down to subcontractors](chapters/11-flowing-down-to-subcontractors.md). Matching their level to the risk they carry.
12. [Keeping it](chapters/12-keeping-it.md). Change control, renewal, and what breaks certification between assessments.

## Part 3: For bid managers

A standalone part, readable without the rest. Framed as protecting margin and win rate, not security telling sales off.

```mermaid
flowchart TD
    C["1. Contract and DEFCONs<br/>DEFCON 658 names the cyber obligations and the standard issue"]
    S["2. Security Aspects Letter<br/>What is sensitive and how it must be handled"]
    R["3. Risk assessment and Def Stan 05-138<br/>Sets the Cyber Risk Profile, and so the DCC level needed"]
    W["4. Statement of work and work orders<br/>Scope, deliverables and security assurance flow-downs"]
    P["5. Supplier's own policies<br/>Apply only where nothing above says otherwise"]
    B["Bid commitments<br/>Once incorporated, they carry the weight of contract terms"]
    C --> S --> R --> W --> P
    B -.-> C
```

Each level must sit inside the one above it; a vague bid line becomes a contract term the security team then has to evidence.

13. [The hierarchy of requirements](chapters/13-the-hierarchy-of-requirements.md). What outranks what, and why a bid promise can end up outranking your own policies.
14. [Issue 3 versus issue 4 in a bid](chapters/14-issue-3-versus-issue-4-in-a-bid.md). The same bid under each, and how the evidence burden changes.
15. [Measurable, not bland](chapters/15-measurable-not-bland.md). Ten common bid phrases, such as "we follow Secure by Design", rewritten with a named control, a metric and an owner.
16. [Choosing the level](chapters/16-choosing-the-level.md). Level 3 for the market story is a fair commercial choice, but it has a cost; the contract sets what is actually required.
17. [The handover](chapters/17-the-handover.md). Turning bid commitments into the security team's evidence plan.

## Part 4: Frameworks and the technical control set (author's view)

DCC proves the supplier is trustworthy. It says little about whether the solution being sold is secure. Contracts try to fill that gap by flowing down extra frameworks, often vaguely. This part gives a better pattern.

```mermaid
flowchart TB
    subgraph S1["Strand 1: supplier assurance"]
        SA["Is the organisation trustworthy?<br/>Def Stan 05-138 issue 4, certified by DCC<br/>Certificates, vetting, processes<br/>Owner: supplier security lead"]
    end
    subgraph S2["Strand 2: solution security"]
        REC["Framework of record: 05-138 issue 4<br/>The contract maps everything else to this"]
        subgraph MID["Middle layer: pick one (no winner yet)"]
            NIST["NIST SP 800-171<br/>Use where NIST is mandated; no RMF needed"]
            CISC["CIS Controls<br/>Threat-ranked; sized by Implementation Group"]
        end
        BEN["Platform baselines: CIS Benchmarks<br/>Testable settings for each platform in the estate"]
        BEN -- traces to --> MID -- traces to --> REC
    end
```

800-53 has no layer of its own. The middle layer is either 800-171 or CIS Controls, and the book presents both with honest pros and cons rather than picking one (author's decision, 2026-12-18; may be revisited). CIS Benchmarks are configuration baselines, not the CIS Controls: keep the two distinct in the text. Benchmarks sit underneath either choice (CIS Safeguard 4.1; 800-171 3.4.1 and 3.4.2).

Using US frameworks is not a weakness. The UK has no equivalent with this technical depth: the NCSC Cyber Assessment Framework is outcome-based, Cyber Essentials covers five controls, and ISO 27002 is guidance rather than configuration. Germany's IT-Grundschutz is the nearest European match, but it is heavy and rarely used in UK defence. NIST and CIS fill a genuine gap, so readers should use them without fear, mapped back to 05-138, ISO 27001 and Cyber Essentials.

18. [Two strands](chapters/18-two-strands.md). Supplier assurance asks whether the organisation has its house in order: certification, vetting, processes. Solution security asks whether the thing delivered to the customer is secure. Different evidence, different owners. Solution security hands off to Secure by Design rather than repeating it.
19. [One framework of record](chapters/19-one-framework-of-record.md). For defence, that is 05-138 issue 4, because DCC certifies against it. Everything else is a reference, mapped once. The contract wording should say "mapped to", never "adopted".
20. [Why "we follow 800-53" says nothing](chapters/20-why-we-follow-800-53-says-nothing.md). Over 1,000 controls and enhancements, with no focus until a baseline is named. Even then it is a catalogue, not configuration. Diagnosis: buyers reach for it because the Cyber Security Model is organisational and they want technical detail. The need is real; the tool is wrong. Author's view, stated plainly: 800-53 is a hammer to crack a nut. People adopt it because it feels safe and everyone has heard of it, not because they know how to use it. Resist it unless you genuinely need a vast global control framework and have the resources to build a custom control set from a real threat and risk posture. Otherwise it is untraceable and a poor compliance tax (house rule: no requirement, no threat, no control). Key point: 800-53 presumes the Risk Management Framework work has been done (SP 800-37, FIPS 199 categorisation, baseline selection from 800-53B). Without that, adopting it has no clear point.
21. [If you want NIST, use 800-171](chapters/21-if-you-want-nist-use-800-171.md). It is already tailored from the 800-53 Moderate baseline for contractors protecting government data, at 97 requirements in Rev 3. It is unavoidable anyway where US work brings in CMMC, which still assesses against Rev 2. Two caveats: it is weighted to confidentiality, so thin on availability and resilience, and it is still not configuration-level. Why it suits suppliers: it is a fixed set with no categorisation step for the supplier to run, so it carries none of the RMF overhead 800-53 assumes. If NIST is genuinely mandated, use 171. Recommending 171 here does not settle the wider 800-171 versus CIS Controls choice, which chapter 22 sets out.
22. [Building the canonical technical control set](chapters/22-building-the-canonical-technical-control-set.md). A method, not a fixed list: 05-138 as the record, a middle layer of either 800-171 or CIS Controls, and platform benchmarks such as CIS Benchmarks for the actual estate. Each benchmark setting traces to the 05-138 control it evidences. Presents both middle-layer options side by side, no winner:

    | Option | For | Against |
    |---|---|---|
    | NIST SP 800-171 | Use where NIST is contractually mandated; no RMF needed; already tailored for contractors; CMMC uses it | Scoped to CUI and weighted to confidentiality; not configuration-level; Benchmarks only arrive via 3.4.1 and 3.4.2 |
    | CIS Controls | Ranked by threat (Community Defense Model, mapped to ATT&CK); sized by Implementation Groups 1 to 3; CIS publishes an 800-53 mapping, giving a migration path; one ecosystem with CIS Benchmarks (Safeguard 4.1) | Not mandated anywhere in UK defence; less familiar to US-facing buyers |

    Worked-example hook: Dai, the Windows XP CNC machine, has no benchmark to apply, so he gets a documented exception plus network segmentation.

[Appendix](chapters/28-appendix-800-53-crosswalk.md): the author's rough crosswalk of 800-53 baselines (Low, Moderate, High, privacy) to CSM v3 risk profiles and CSM v4 levels. Clearly labelled as unofficial. NIST baselines rate the impact of one system; the Cyber Security Model rates the supplier and the contract, so it can only ever be an approximate fit. Kept for organisations already on 800-53. For them, the advice is to make every effort to migrate: either to a custom baseline taken from 800-53B Low, Moderate or High and then tailored, or to 800-171 as the more focused fit. If NIST is genuinely mandated, migrate to 171.

## Part 5: Worked examples

Aces High Precision is a fictional Welsh tier-two engineering firm, about 80 staff, machining parts for drone and armoured vehicle makers.

Played in the Secure by Design manner: a light-hearted wrapper, real mechanics underneath. Aces High machines parts for the Army's Mk 2 Mechanical Pony, a carbon-fibre cavalry horse. Its oldest CNC machine, Dai, runs Windows XP and nobody dares reboot him. After the takeover, its parent is a rail-and-confectionery group.

| Example | Aces High's situation | What it teaches |
|---|---|---|
| [A. The lost bid](chapters/23-example-a-the-lost-bid.md) | Rushed security answer: a Secure by Design slide, headcount numbers, "appropriate monitoring". Loses to a rival who named a DCC level, showed scope and attached evidence | Vague promises lose on quality, not price |
| [B. Standalone certification](chapters/24-example-b-standalone-certification.md) | Google Workspace, AWS customer drawing portal, legacy CNC factory network. Aims for Level 3, lands Level 2 | Scoping a small estate; operational technology in scope |
| [C. Level 2 to Level 3](chapters/25-example-c-level-2-to-level-3.md) | Gap plan over the following year | The last mile and its evidence |
| [D. After the takeover](chapters/26-example-d-after-the-takeover.md) | Bought by a rail-and-confectionery group. Group provides HR, payroll, finance, service desk, possibly identity | Scope expands through shared services; the hardest Level 3 controls bite here |
| [E. The winning bid](chapters/27-example-e-the-winning-bid.md) | Next bid written with measurable commitments; wins | Bid promises become the assessment evidence |

Optional third company on a different cloud, for example a small software house, if a contrasting estate is needed.

## Evidence base and open questions

| Claim | Status | Source |
|---|---|---|
| Issue 4 covers whole-organisation security and resilience; issue 3 focused on MOD Identifiable Information | Established | [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) |
| CSM v4 required for new risk assessments from December 2025 | Established | [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf) |
| A DCC certificate at the right level meets issue 4 controls under DEFCON 658 | Established | [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf) |
| MOD publishes a mapping from issue 4 to common frameworks | Established | [gov.uk mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) |
| 800-171 Rev 3 is tailored from the 800-53B Moderate baseline | Established | [NIST FAQ](https://csrc.nist.gov/files/projects/protecting-controlled-unclassified-information/documents/FAQ/FAQ-SP800-171R3-171AR3.pdf) |
| 800-171 Rev 3 has 97 requirements, down from 110 in Rev 2 | Established | [Crowell client alert](https://www.crowell.com/en/insights/client-alerts/nist-releases-final-version-of-nist-sp-800-171-revision-3) |
| CMMC currently assesses against 800-171 Rev 2 | Established, check before print | [DARPA CMMC training](https://www.darpa.mil/sites/default/files/attachment/2026-01/cmmc-20-tech-office-training.pdf) |
| Level 3 carries more controls than Level 2 (144 versus 139) | Established | Def Stan 05-138 issue 4; level table in [Secure by Design chapter 5](https://github.com/framey666/sbd-minus-smoke-and-mirrors) |
| Level 1 to Level 2 adds 41 controls (including 0002, Cyber Essentials Plus) and drops 2300, 2502 and 2504, which give way to stronger versions such as 2503 and 2505 (net +38). Level 2 to Level 3 adds 1204, 2209, 2415, 2425, 3102 and 4202, and drops 3101, which 3102 supersedes (net +5) | Established (checked 2026-12-18) | [Def Stan 05-138 issue 4, Table 1](https://assets.publishing.service.gov.uk/media/664f42a7993111924d9d3ad8/Def_Stan_05_138_issue_4.pdf) |
| IASME uses the same assessment method and sampling at every level | Established | [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) |
| Pass marks: Levels 1 and 2 need 80 per cent of points per objective and no control at 0; Levels 0 and 3 need every control fully met. Level 3 is reached only by a hybrid Level 2 and 3 assessment (145 controls) that awards Level 2 if the Level 3 bar is missed but the Level 2 bar is met | Established | [IASME DCC Applicant Guide v2.2](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf), "DCC Scoring Guide" |
| A CSM v4 Cyber Improvement Plan records the level to be reached and the date, with optional interim levels. It has no field for individual gaps | Established (checked 2026-12-23) | [MOD CIP template](https://www.gov.uk/government/publications/cyber-improvement-plan-cip) |
| 3102 in practice means outsourced MDR for most suppliers, not an in-house SOC (IASME: a staffed 24x7 SOC is not necessarily required) | Assumption | Chapter 10 |
| Relative cost of reaching Level 2 versus running Level 3 | Assumption | Chapter 10 |
| Level 2 is the wall (breadth); Level 3 is the cliff edge (one partial control drops you to Level 2) and then the running cost of 24x7 monitoring, usually outsourced MDR | Author's view | No pass rates by level published by IASME as at 2026-12-18 ([IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) and DCC pages checked) |
| 800-53 presumes the RMF: system categorisation, then baseline selection and tailoring | Established | [NIST SP 800-37 Rev 2](https://csrc.nist.gov/pubs/sp/800/37/r2/final), [FIPS 199](https://csrc.nist.gov/pubs/fips/199/final), [SP 800-53B](https://csrc.nist.gov/pubs/sp/800/53/b/upd1/final) |
| 800-171 is a fixed requirement set with no categorisation step for the supplier | Established | [NIST SP 800-171 Rev 3](https://csrc.nist.gov/pubs/sp/800/171/r3/final) |
| CIS Controls are prioritised by threat and sized by Implementation Group | Established | [CIS Controls](https://www.cisecurity.org/controls), [CIS Community Defense Model](https://www.cisecurity.org/insights/white-papers/cis-community-defense-model-2-0) |
| Resist 800-53 unless you need a global framework and can tailor it from real threats | Author's view | Chapter 20 |
| 800-53 baselines map roughly to CSM levels | Author's view | Appendix crosswalk, labelled unofficial |

### Decisions

| Date | Decision |
|---|---|
| 2026-12-17 | No employer publication review needed |
| 2026-12-17 | Worked-example firm renamed Aces High Precision (Halyard Precision clashed with real UK firms; no match found for the new name) |
| 2026-12-18 | Chapter 10 framing: "Level 2 is the wall, Level 3 is the running cost." Replaces the earlier control-count argument, which a net 5-control gap could not carry |
| 2026-12-18 | 800-53 chapters worded firmly as author's view: resist 800-53 unless genuinely needed and properly tailored; it presumes the RMF |
| 2026-12-18 | Keep the 800-53 crosswalk appendix, with migration advice: tailored 800-53B baseline, or 800-171 |
| 2026-12-18 | Chapter 10 framing revised after reading the IASME Applicant Guide v2.2 scoring rules: Level 2 is the wall: breadth. Level 3 is the cliff edge: one partial control and you fall back to Level 2, then pay someone to watch at 3 a.m. to stay there. Combines the breadth argument with the Level 3 pass bar |
| 2026-12-18 | Middle layer: present both 800-171 and CIS Controls with pros and cons; no winner for now |
| 2026-12-18 | Chapter 10 line softened: "...then pay someone to watch at 3 a.m. to stay there." IASME says 3102 does not necessarily need a staffed 24x7 SOC; the body says most suppliers will buy outsourced MDR, not build a SOC. |
| 2026-12-31 | Shorten the book. "Good enough" and "Checkpoint" merged; "What you produce" moved to one appendix; "A note on frameworks" kept in Part 4 only; Chapter 2 phrasebook moved to the glossary; issue 3 contracts moved from Chapter 8 to Chapter 5 |
| 2026-12-31 | Chapter 22 keeps both its decision table and its flowchart for now. Review later whether it needs both |

### Open questions

- [ ] Middle layer: the author may later pick 800-171 or CIS Controls. Until then, present both. Test in chapter 22 whether choosing CIS Controls drops anything fundamental.

### Before publication

- [x] Verify the per-level control lists against the Def Stan 05-138 issue 4 text (done 2026-12-18: counts 3 / 101 / 139 / 144 reproduce exactly from Table 1).
- [ ] If IASME still publishes no DCC pass rates by level, request them from IASME and update chapter 10 and the evidence table.
- [ ] Ask MOD (CyDR) or IASME whether a DCC certificate satisfies a contract that still names an issue 3 profile. ISN 2026/02 covers issue 4 onwards only. Update chapter 5 with the answer.
- [ ] Ask IASME whether partial controls are tolerated at Level 3 in practice (the Applicant Guide v2.2 says every control must be fully met, but assessors may adjust scores by a point), and update chapter 10 with the answer.
