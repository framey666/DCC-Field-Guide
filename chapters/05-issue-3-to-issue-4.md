> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 5: Issue 3 to issue 4, how hard is it really?

You've done this before. For years you answered Supplier Assurance Questionnaires at Low or Moderate under issue 3, agreed the odd remediation plan, and nobody complained. You hold Cyber Essentials Plus. Perhaps you hold ISO/IEC 27001 as well. Now someone senior wants to know how much work issue 4 is, and whether it can be done by the end of the quarter.

The honest answer is that it depends less on the controls than people expect, and more on the scope than anyone wants to hear.

This chapter is a plain-language migration guide. It sets out what actually changed between the issues, explains why there's no neat conversion from old profiles to new levels, and shows how to reuse Cyber Essentials and ISO/IEC 27001 evidence through MOD's own mapping without fooling yourself about what that mapping proves. It ends with what to do if your contract still names an issue 3 profile.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), revision note | Five profiles (N/A, Very Low, Low, Moderate, High) become four levels (0 to 3), with new controls at each level | Established |
| Same, "Changes since previous issue" | Scope rewritten to the supplier's "overarching corporate or enterprise environment". MOD Identifiable Information "no longer referenced". Incident reporting removed because DEFCON 658 covers it | Established |
| [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), paras 7 to 12 | From 3 December 2025, new Risk Assessments use CSM v4; annual SAQ reviews resume; suppliers get a v4 level before each anniversary. Project teams asked to allow for issue 4's tougher resilience requirements when setting remediation timescales in FY2025/26 | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), para 8 | The same allowance, restated for calendar year 2026 | Established |
| [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) | Issue 3 "primarily focused on the protection of MOD Identifiable Information"; issue 4 takes a whole-organisation approach and no longer addresses data classification. No other certification gives direct compliance with the 05-138 controls | Established |
| [MOD mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) (v1) | Maps each issue 4 control to CAF v3.1, NIST SP 800-171 Rev 3, 800-172, NIST CSF 1.1 and 2.0, Cyber Essentials, ISO/IEC 27001:2022, ISO 22301 and ISO/IEC 27701. Warns that organisations "must not assume" a mapped requirement fully satisfies a 05-138 control, because other standards may have narrower scope | Established |
| [DCPP Industry Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide) (2018), para 16 | Under issue 3: Very Low meant Cyber Essentials; Low meant Cyber Essentials Plus plus further controls; Moderate and High added more | Established, legacy |

The first-year allowance is worth reading carefully. It was about timescales, not standards: issue 4 applied in full, and project teams were asked to be realistic about how quickly suppliers could close the gaps. At the time of writing it covers calendar year 2026. Don't assume it carries into 2027. Check the current position before you rely on it.

## Think of it like this

You've insured your car for years. The policy covered the car, and you kept it in good order: serviced, locked, alarmed. Now the insurer says the new policy covers your household. Same insurer, similar questions, a few new ones. But "household" includes the house, the shed, the teenager's moped and the caravan you'd forgotten was at your brother's.

The questions are the controls. The household is the scope. Most people worry about the questions. The caravan is what gets them.

## Two steps, not one

The move from issue 3 to issue 4 is really two changes, and they are not the same size.

| Dimension | Issue 3 | Issue 4 | Size of change (author's view) |
|---|---|---|---|
| Profiles | Five: N/A, Very Low, Low, Moderate, High | Four: Level 0 to Level 3 | Small. New labels, fresh Risk Assessment |
| Controls | Profile-specific, layered on Cyber Essentials | 148 controls in four CAF-shaped objectives; 3, 101, 139 or 144 at each level | Moderate. Familiar themes, some new expectations, notably resilience, monitoring and assurance |
| What's protected | MOD Identifiable Information | "Data": anything you handle to carry out your Functions, whoever owns it | Large |
| Scope | In practice, the systems that held MODII | Business-critical operations across the legal entity | Large |
| Who checks | You, by SAQ, per contract | An independent Certification Body, once, for the organisation | Large, but that's a DCC change, not an issue 4 one |

The controls are the smaller step. If you were genuinely meeting a Moderate profile across the systems that held MOD data, much of what you did will map across. The catch is in the last two rows. Controls you applied to a ring-fence now have to apply to everything the business can't run without. That's usually more systems, more sites, and some that nobody calls IT.

## Why there's no conversion table

People ask for a table that turns Moderate into Level 2. There isn't one, from MOD or anyone else, and this book doesn't offer one.

The old profiles and the new levels answer different questions. An issue 3 profile rated the exposure of MOD's information on a contract. An issue 4 level rates how much organisational resilience a supplier needs for the risk the contract carries. A contract with modest MODII and a supplier whose loss would stall a programme could move up. A contract with lots of sensitive information but little dependence on the supplier's continuity could move down. The scoring isn't published, so nobody outside MOD can predict which.

The only reliable translation is a fresh Risk Assessment. Ask for a CSM v4 level and RAR ([Chapter 3](03-how-the-level-is-set.md)). In the meantime, size your gap against the level you expect, and check it when the new RAR arrives.

> **Myth: "We were Moderate, so we're Level 2."** Maybe. Or Level 1, or Level 3. A Moderate profile and a Level 2 requirement come from different questions about different things. [Secure by Design, Chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/05-supply-chain/) makes the same point: evidence mapped to an old profile doesn't simply carry across.

## Reusing what you already have

You don't start from nothing. MOD's mapping document does a lot of the comparison for you. Counting its columns against Table 1 gives a sense of how far your existing evidence reaches.

| Level | Controls | Mapped to Cyber Essentials | Mapped to ISO/IEC 27001:2022 | Mapped to either | Mapped to neither |
|---|---|---|---|---|---|
| Level 1 | 101 | 17 | 58 | 61 | 40 |
| Level 2 | 139 | 28 | 86 | 94 | 45 |
| Level 3 | 144 | 29 | 90 | 98 | 46 |

Counted from the [MOD mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) v1, using the standard's own level columns. Established as counts; what they mean is the author's view.

Read that carefully. It says that about two-thirds of the controls at Levels 2 and 3 have some alignment with Cyber Essentials or ISO/IEC 27001. It doesn't say two-thirds of the work is done. Three reasons.

The ISO column is a tick, not a clause. The mapping marks alignment with ISO/IEC 27001:2022 but doesn't say which Annex A control. You still have to find your evidence and show it meets the 05-138 wording, which is often more specific.

Your certificate's scope is probably narrower. An ISO/IEC 27001 certificate covers its statement of scope. If that's "the provision of our customer portal", it says nothing about the factory. MOD's own covering note makes exactly this point. Cyber Essentials has the same issue: IASME's FAQ says your Cyber Essentials scope must cover any internet-connected devices within your DCC scope. A Cyber Essentials Plus certificate scoped to head office won't stretch.

The unmapped third is where the specific work is. At Level 2, the 45 controls with no Cyber Essentials or ISO mapping cluster in a few places.

| Principle | Unmapped at Level 2 | Examples (IDs only) |
|---|---|---|
| Data security (23xx) | 11 | Remote access, wireless, removable media, email authentication, working locations |
| System security (24xx) | 10 | Penetration testing, change management, NTP, authentication feedback |
| Identity and access (22xx) | 7 | Least functionality, service accounts, first-time passwords |
| Resilient networks and systems (25xx) | 5 | Maintenance, remote maintenance MFA, transport of backups |
| Physical access (15xx) | 4 | All four |
| Personnel security (27xx) | 3 | Pre-employment checks, vetting, joiners and leavers |
| Others | 5 | Network diagrams, internal controls assurance, automated asset inventory, audit reporting, business continuity risk |

Many of these will exist in some form in a well-run organisation. They're unmapped because ISO/IEC 27001 and Cyber Essentials don't ask for them at this level of detail, not because nobody does them. But nothing hands you the evidence. Plan for them by name.

One practical tip. Use the standard, not the mapping document, for which controls apply at which level. The mapping's level columns don't match Table 1 exactly: v1 marks 2300 as Level 3 only, where the standard has it at Level 1. Use the mapping for what it's for, which is cross-references.

## What you actually do

```mermaid
flowchart TB
    accDescr: Gap analysis flow. Start from the control register at the target level and add mapping columns for Cyber Essentials and ISO/IEC 27001. For each control: if there is no existing evidence, it is a control gap to build. If there is evidence but its scope does not cover all business-critical operations, it is a scope gap to extend. If the scope does cover them, reuse it and check the wording matches 05-138. All three outcomes feed the gap register.
    A["Control register at target level<br/>(Chapter 4)"] --> B["Add mapping columns:<br/>Cyber Essentials, ISO/IEC 27001"]
    B --> C{"Existing evidence<br/>for this control?"}
    C -- yes --> D{"Does its scope cover all<br/>business-critical operations?"}
    D -- yes --> E["Reuse. Check the wording<br/>matches 05-138"]
    D -- no --> F["Scope gap:<br/>extend the control"]
    C -- no --> G["Control gap:<br/>build it"]
    E --> H["Gap register"]
    F --> H
    G --> H
```

**1. Start from your control register.** Built from Table 1 at your target level ([Chapter 4](04-def-stan-05-138-issue-4.md)).

**2. Add the mapping columns.** Paste the Cyber Essentials and ISO/IEC 27001 columns from MOD's mapping document against each control ID. Add any other framework you hold evidence for.

**3. For each mapped control, find the evidence and its scope.** Write down what the evidence covers. Be literal: which systems, which sites, which entity.

**4. Sort every control into one of three gaps.** No gap: evidence exists and covers the scope. Scope gap: the control exists but only in part of the business. Control gap: it doesn't exist. Most suppliers coming from issue 3 find more scope gaps than control gaps.

**5. Re-read your old SAQ answers against the scope gaps.** Every "yes" that was true only inside the ring-fence is a scope gap. [Chapter 1](01-why-dcc-exists.md) called these the ring-fence list.

**6. Size the work by gap type, not control count.** A scope gap on 20 controls that all touch one factory network may be one project. A single control gap like continuous monitoring may be a contract for a service.

**7. Recheck when the v4 RAR arrives.** If the level differs from the one you assumed, re-filter and rerun.

## When the contract still says issue 3

Some suppliers are still delivering under a contract that names an issue 3 Cyber Risk Profile, Very Low to High, and nothing newer has come through. MOD's position is plain: suppliers "should continue to comply with existing contractual obligations", and any change will come "through established procurement, commercial or contract-management processes" ([CSM guidance](https://www.gov.uk/guidance/cyber-security-model), 10 December 2026). Established. The issue 3 obligation stands until someone changes it.

That doesn't mean running two programmes. The approach in this book holds. What changes is what you map to and what you hand over.

| Layer | Contract names an issue 4 level | Contract still names an issue 3 profile |
|---|---|---|
| Framework of record | 05-138 issue 4, at your level | Still issue 4, as the target. The issue 3 profile becomes a second column you map to, because it's what the contract binds you to |
| Middle layer ([Chapter 22](22-building-the-canonical-technical-control-set.md)) | 800-171 or CIS Controls | Unchanged |
| Build and evidence | One evidence index ([Chapter 8](08-building-the-evidence-pack.md)) keyed to issue 4 IDs | The same index, the same evidence |
| Output | DCC certificate and a CSM v4 response | Whatever the contract asks for against the issue 3 profile, plus a DCC readiness view kept ready for the next amendment, anniversary or bid |

The table is the author's view. The reasoning is simple: the evidence is the expensive part, and it doesn't care which issue it's mapped to. The whole choice, issue 3 branch included, is drawn as a flowchart in [Chapter 22](22-building-the-canonical-technical-control-set.md#the-whole-decision-in-one-picture).

Keep issue 4 as the record for two reasons. Every new Risk Assessment and every anniversary review is heading there ([ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), paras 7 to 10, established). And issue 4's scope is wider. Evidence built for the wider scope usually covers the narrower one. The reverse isn't true. (Author's view.)

The extra work is the issue 3 column. MOD's mapping document covers issue 4 only, and there's no conversion table, so you build it yourself, against the profile your contract names. Most issue 3 rows should land on an issue 4 control you already evidence. A few won't: anything written specifically about handling MOD Identifiable Information, which issue 4 no longer references, needs its own row and its own evidence. Assumption: a few days' work for an index the size of Level 2, done once and then maintained.

Three things to know before you settle in.

**1. Don't wait for the change.** ISN 2025/07 says suppliers on existing contracts will be told their v4 level and RAR before the contract anniversary (para 9), asks suppliers to comply with the latest issue of 05-138 (para 10), and tells you to ask your delivery team or buyer if you want an updated Risk Assessment sooner (para 11). Established. That a stuck contract moves only at amendment, renewal or anniversary is an assumption: it depends on how your contract cites 05-138. If the anniversary has passed with no v4 RAR, ask.

**2. A DCC certificate may not discharge an issue 3 obligation.** [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf) tells buyers to accept DCC at an equal or higher level against 05-138 "Issue 4, onwards" (paras 5 and 6), and its table maps DCC levels to issue 4 levels only (para 7). Whether a certificate satisfies an issue 3 profile is not established. Offer it anyway, alongside the request for a v4 RAR, and get the buyer's answer in writing.

**3. Tell one story.** The issue 3 response and your DCC scope attestation describe the same business. If they disagree, the signed attestation wins and the other looks careless, or worse. In practice the issue 3 response is now often a prime's own questionnaire, because MOD's tool runs on CSM v4 (assumption). [Chapter 14](14-issue-3-versus-issue-4-in-a-bid.md) tells the bid-side version of this story.

> **Myth: "We're on issue 3, so issue 4 can wait until the contract changes."** It can wait until the anniversary review, the next bid or the prime's next questionnaire. Then you start a level-sized gap with a deadline attached. Building to issue 4 now and mapping back to issue 3 costs one extra column.

What you should be holding by now is in the [list of artefacts](30-appendix-artefacts.md#part-1-theory).

## The trap

The first trap is carrying the ring-fence forward. The team takes its issue 3 answers, finds them still true, and reports issue 4 as nearly done. They're true for the systems that held MOD data. Issue 4 asks about the business. The ring-fence was the whole trick, and it's exactly what issue 4 removed.

The second is the certificate halo. A supplier holds ISO/IEC 27001 and Cyber Essentials Plus and assumes DCC is a formality. Then the Certification Body reads the scope statements. The ISO certificate covers one service. The Cyber Essentials Plus excludes the factory because it was easier. IASME is clear that no certification gives direct compliance with the 05-138 controls. Certificates are evidence, not exemptions.

The third is counting controls. Someone sees 139 controls, notes that 94 map to existing standards, and reports a 68 per cent head start. The 45 unmapped controls are listed by name and costed. The 94 mapped ones aren't checked for scope. Six months later most of the work turns out to be in the 94.

## For bid managers

Issue 4 replaced issue 3 for new Risk Assessments from December 2025. If a bid still quotes an old profile (Very Low, Low, Moderate, High), ask the buyer for the current level. Don't convert it yourself.

Existing certificates help but don't count as DCC. ISO/IEC 27001 and Cyber Essentials Plus are useful evidence; neither satisfies a DCC requirement on its own, and MOD's guidance says Cyber Essentials isn't a substitute for DCC where DCC is specified. If you're not yet certified at the level a bid needs, say so, and offer a Cyber Improvement Plan. [Chapter 14](14-issue-3-versus-issue-4-in-a-bid.md) walks through the same bid under each issue.

## Aces High corner

> **Notional example.** Aces High Precision, its certificates and its brother's caravan are fictional. Any resemblance to a real ISO scope statement is the kind of thing auditors see every week.

Aces High holds two certificates. Cyber Essentials Plus, renewed every year, scoped to "head office and cloud services", which in practice means Google Workspace and the laptops. And ISO/IEC 27001, obtained three years ago because a prime asked for it, scoped to "the provision of the customer drawing portal". The factory network appears in neither.

Bethan builds the gap register against Level 3: 144 controls, mapping columns pasted in, evidence and scope checked for each.

| Gap type | Controls | What it mostly is |
|---|---|---|
| No gap | 31 | Governance, policy and the portal's controls where the portal is the whole story |
| Scope gap | 62 | Controls that exist on the portal or in Workspace but not on the factory network |
| Control gap | 51 | Nothing equivalent anywhere: monitoring, threat intelligence, exercised response, several physical and personnel controls |

The managing director looks at the 51 and asks for a budget. Bethan points at the 62.

The scope gaps are almost all the same gap. Patching, secure configuration, MFA, logging, backup, change management: each exists, each has evidence, and each stops at the edge of the portal or at the office door. The factory network, which machines every part Aces High sells, has none of them. It has Dai, the shared PC that loads him, a dozen newer CNC machines and a switch under a workbench.

The finding nobody expected was in the Cyber Essentials Plus scope. When Aces High first certified, the assessor had suggested excluding the factory network because it was "operational technology and separately segmented". Bethan went to look at the segmentation. It turned out to be a label on the switch that said "FACTORY – DO NOT PLUG INTO OFFICE". The shared PC that loads Dai has two network cables. One goes to the factory switch. The other goes to the office.

So the factory isn't segmented, which means it was arguably always in Cyber Essentials scope, and it's certainly in DCC scope, because the business can't make a fetlock joint without it. Under issue 3, nobody asked. Under issue 4, it's 62 controls and one label. [Chapter 7](07-scoping.md) is where Aces High draws the boundary properly.

## Checkpoint

| | Good enough | Not yet |
|---|---|---|
| Starting point | Gap register built from Table 1 and the MOD mapping, with the unmapped controls listed by name | "We've got ISO, so we're most of the way there" |
| Scope | Every reused control checked against business-critical operations | Evidence reused without reading the certificate's scope |
| Gap types | Scope gaps and control gaps separated and sized | One list, sorted by control ID |
| Level | Sized against an expected level, with a plan to recheck on the v4 RAR | Sized against a converted old profile |
| Timing | Plan accounts for the first-year allowance ending | Plan assumes the allowance continues |
| Issue 3 contracts, if any | The old profile is a column in your index, and you've asked for a v4 RAR | Two programmes, or waiting to be told |

If the middle column describes you, you know how big the gap really is, and where it sits. Next: [who assesses you](06-who-assesses-you.md), and what they'll be looking for.
