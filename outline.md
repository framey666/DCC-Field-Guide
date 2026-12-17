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
2. [Translating MOD language](chapters/02-translating-mod-language.md). Risk assessment, Cyber Risk Profile, DEFCON 658, Security Aspects Letter, in plain security terms.
3. [How the level is set](chapters/03-how-the-level-is-set.md). The contract's risk profile decides it, not the supplier's ambition.
4. [Def Stan 05-138 issue 4 underneath](chapters/04-def-stan-05-138-issue-4.md). Control structure, and the shift from protecting MOD data to whole-organisation resilience.
5. [Issue 3 to issue 4: how hard is it really?](chapters/05-issue-3-to-issue-4.md) Plain-language migration guide. Controls are the smaller step; scope is the big one. Reuse of ISO 27001 and Cyber Essentials via the MOD mapping.
6. [Who assesses you](chapters/06-who-assesses-you.md). Certification bodies, what they look for, and how a certificate is reused across contracts.

## Part 2: Practice

Each chapter maps requirements to the evidence an assessor accepts, not just the control wording.

7. [Scoping](chapters/07-scoping.md). Draw the boundary first. Includes the parent-company problem: shared HR, payroll, finance, service desk and identity. If the group service desk can reset a defence engineer's password, it is in scope.
8. [Building the evidence pack](chapters/08-building-the-evidence-pack.md). What good looks like, what gets marked down, how to keep it current.
9. [Assessment day](chapters/09-assessment-day.md). Preparation, interviews, sampling, handling findings.
10. [The last mile to Level 3](chapters/10-the-last-mile-to-level-3.md). The hardest controls, why they bite, and the evidence that closes them.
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
        NIST["NIST layer, optional: SP 800-171<br/>Tailored from 800-53 Moderate; needed for CMMC"]
        CIS["Platform baselines: CIS benchmarks<br/>Testable settings for each platform in the estate"]
        CIS -- traces to --> NIST -- traces to --> REC
    end
```

800-53 has no layer of its own: 800-171 covers the NIST need, and CIS covers the configuration detail buyers are really after.

Using US frameworks is not a weakness. The UK has no equivalent with this technical depth: the NCSC Cyber Assessment Framework is outcome-based, Cyber Essentials covers five controls, and ISO 27002 is guidance rather than configuration. Germany's IT-Grundschutz is the nearest European match, but it is heavy and rarely used in UK defence. NIST and CIS fill a genuine gap, so readers should use them without fear, mapped back to 05-138, ISO 27001 and Cyber Essentials.

18. [Two strands](chapters/18-two-strands.md). Supplier assurance asks whether the organisation has its house in order: certification, vetting, processes. Solution security asks whether the thing delivered to the customer is secure. Different evidence, different owners. Solution security hands off to Secure by Design rather than repeating it.
19. [One framework of record](chapters/19-one-framework-of-record.md). For defence, that is 05-138 issue 4, because DCC certifies against it. Everything else is a reference, mapped once. The contract wording should say "mapped to", never "adopted".
20. [Why "we follow 800-53" says nothing](chapters/20-why-we-follow-800-53-says-nothing.md). Over 1,000 controls and enhancements, with no focus until a baseline is named. Even then it is a catalogue, not configuration. Diagnosis: buyers reach for it because the Cyber Security Model is organisational and they want technical detail. The need is real; the tool is wrong.
21. [If you want NIST, use 800-171](chapters/21-if-you-want-nist-use-800-171.md). It is already tailored from the 800-53 Moderate baseline for contractors protecting government data, at 97 requirements in Rev 3. It is unavoidable anyway where US work brings in CMMC, which still assesses against Rev 2. Two caveats: it is weighted to confidentiality, so thin on availability and resilience, and it is still not configuration-level.
22. [Building the canonical technical control set](chapters/22-building-the-canonical-technical-control-set.md). A method, not a fixed list: 05-138 as the record, optional 800-171 as the NIST layer, and platform benchmarks such as CIS for the actual estate. Each benchmark setting traces to the 05-138 control it evidences.

[Appendix](chapters/28-appendix-800-53-crosswalk.md): the author's rough crosswalk of 800-53 baselines (Low, Moderate, High, privacy) to CSM v3 risk profiles and CSM v4 levels. Clearly labelled as unofficial. NIST baselines rate the impact of one system; the Cyber Security Model rates the supplier and the contract, so it can only ever be an approximate fit.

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
| Level 3 is harder to achieve than Level 2 | Assumption (anecdotal) | Needs pass-rate data by level |
| 800-53 baselines map roughly to CSM levels | Author's view | Appendix crosswalk, labelled unofficial |

### Open questions

- [x] Does the employer require publication review before writing starts?
- [x] Check "Aces High Precision" is not a registered company name (renamed from Halyard Precision, which clashed with real UK firms; no match found).
- [ ] Find published DCC pass rates by level to support chapter 10.
- [ ] Decide how strongly to word the author's-view chapters on 800-53.
- [ ] Decide later in the book: NIST 800-171 versus CIS Controls as the middle layer. Set out pros and cons, and reassure readers that choosing CIS drops nothing fundamental.
