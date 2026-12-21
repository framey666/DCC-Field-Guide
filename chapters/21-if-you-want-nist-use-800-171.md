> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

> **Part 4 is the author's view.** Facts are sourced and labelled. The recommendations are opinion.

# Chapter 21: If you want NIST, use 800-171, or someone has already done the tailoring

[Chapter 20](20-why-we-follow-800-53-says-nothing.md) argued that "comply with 800-53" usually means nothing, because nobody has done the categorisation and tailoring that give it a point. That leaves a fair question. What if NIST really is required? A US-owned prime, a contract clause that won't move, a customer who simply trusts NIST more than anything else.

My answer is short. If you need NIST, use NIST SP 800-171. Somebody has already done the tailoring for you, for exactly the kind of organisation you are.

This chapter explains why, and is honest about where 800-171 falls short. It doesn't settle the wider choice between 800-171 and CIS Controls for the middle layer of your technical control set. That's still open, and [Chapter 22](22-building-the-canonical-technical-control-set.md) sets out both.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [NIST SP 800-171 Rev 3](https://csrc.nist.gov/pubs/sp/800/171/r3/final) (May 2024) | Security requirements for protecting Controlled Unclassified Information (CUI) in non-federal systems. Introduces organisation-defined parameters. Adds three families: Planning, System and Services Acquisition, and Supply Chain Risk Management | Established ([NIST news, May 2024](https://csrc.nist.gov/news/2024/updated-security-requirements-for-protecting-cui)) |
| Same, by count | 97 requirements, down from 110 in Rev 2 | Established ([Crowell summary](https://www.crowell.com/en/insights/client-alerts/nist-releases-final-version-of-nist-sp-800-171-revision-3)) |
| [NIST FAQ on 800-171 Rev 3](https://csrc.nist.gov/files/projects/protecting-controlled-unclassified-information/documents/FAQ/FAQ-SP800-171R3-171AR3.pdf) | The requirements reflect the 800-53 Rev 5 catalogue and the 800-53B Moderate baseline, tailored through a published CUI overlay | Established |
| [US DoD CMMC FAQ](https://dowcio.war.gov/Portals/0/Documents/CMMC/FAQsv6.pdf) (July 2026) | A class deviation keeps 800-171 Rev 2 as the standard CMMC Level 2 assesses against, until Rev 3 is brought in by rulemaking | Established, at the time of writing. Check |
| [DoD CIO memo implementing the CMMC Phase 2 suspension](https://dodcio.defense.gov/Portals/0/Documents/Library/ImplementingSuspensionCMMC-PhaseII.pdf) (July 2026) | Suspends the November 2026 move to required third-party CMMC assessments. DFARS 252.204-7012 stays in effect; 800-171 Rev 2 still enforced through Level 1 and Level 2 self-assessment | Established, at the time of writing. Check |
| [MOD mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) (v1) | Maps 124 of the 05-138 controls to 800-171 Rev 3 | Established |

Two facts do most of the work. 800-171 is the Moderate baseline already tailored, by NIST, for contractors. And the MOD has already mapped 05-138 to it.

## Think of it like this

You need a suit for a wedding. You could buy a bolt of cloth and a pattern book with 1,200 patterns, learn to choose, measure and cut, and make one. Or you could buy one off the peg, from a range made for people roughly your shape, and have the trousers taken up.

800-53 is the cloth and the pattern book. 800-171 is off the peg, cut for contractors. You'll still need some alterations. But you won't need to learn tailoring.

## Why 800-171 suits suppliers

**It's already tailored.** The hard part of 800-53, choosing and tailoring a baseline, has been done by NIST for contractors protecting government information. You don't run FIPS 199 categorisation. You don't select from 800-53B. You don't write a justification for every removed control. The set is fixed.

**It's a sensible size.** 97 requirements in Rev 3. That's a set one organisation can own, evidence and understand, which matters more than completeness.

**It's already mapped.** The MOD's own mapping links 124 of the 05-138 controls to 800-171 Rev 3. If a customer wants to see your controls in NIST terms, much of the translation exists. (Author's view: a mapping helps you explain, not prove. The MOD's warning about scope applies.)

**It's unavoidable in US work anyway.** If you handle CUI for US defence programmes, DFARS 252.204-7012 and CMMC will bring 800-171 to you whether you like it or not. (At the time of writing, required third-party CMMC assessments are suspended. Self-assessment against 800-171 isn't. The requirement stays; only the checker changes.) Using it as your NIST reference means one NIST set, not two.

**It carries none of the RMF overhead.** This is the point I'd underline. 800-53 assumes a risk management process around it. 800-171 doesn't ask the supplier to run one. That's exactly why it suits a supplier who must use NIST but isn't a US federal agency.

## Where it falls short

**It's weighted to confidentiality.** It was written to protect CUI. It's thinner on availability and resilience than 05-138 issue 4, which has a whole objective on resilience and response. Don't assume an 800-171 implementation covers business continuity or operational resilience.

**It isn't configuration.** Like 800-53, it says what outcome to achieve, not how to set a firewall or harden a server. Platform benchmarks still sit underneath ([Chapter 22](22-building-the-canonical-technical-control-set.md)).

**Its scope is CUI, not the business.** An 800-171 implementation is scoped to the systems that hold CUI. 05-138 issue 4 is scoped to the business. Don't let an 800-171 scope shrink your DCC scope by habit.

**Two revisions are live at once.** CMMC assesses against Rev 2, at the time of writing. The MOD mapping uses Rev 3. If you work on both sides of the Atlantic, you may need both.

## What you actually do

1. **Check whether NIST is really required.** Read the contract. A clause naming NIST is a requirement. A customer who mentions NIST in a meeting is a preference. A bid answer that said "we follow NIST" is a problem you created ([Chapter 13](13-the-hierarchy-of-requirements.md)).

2. **If it is required, propose 800-171.** Where a contract or statement of work names 800-53 without a tailored baseline, offer 800-171 as the tailored set. Explain that it's derived from 800-53 Moderate, so the customer's intent is respected.

3. **Map it as a column, not a new register.** Keep 05-138 as the record ([Chapter 19](19-one-framework-of-record.md)). Use the MOD mapping's 800-171 Rev 3 column. If you also need Rev 2 for CMMC, add your own Rev 2 column and label it as yours.

4. **Fill the gaps from 05-138.** Where 800-171 is thin, such as resilience, recovery and business continuity, your 05-138 controls already cover it. Say so.

5. **Fix the organisation-defined parameters.** Rev 3 asks you to set values, such as how often to review accounts. Use the same values as your 05-138 evidence, so you have one number, not two.

6. **Keep benchmarks underneath.** 800-171's configuration requirements (03.04.01 and 03.04.02 in Rev 3) are where platform benchmarks come in. They're the bridge from requirement to setting.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| NIST requirement note | Is NIST required, and by which clause? | Bid and contract decisions |
| 800-171 Rev 3 column | From the MOD mapping, on the 05-138 register | Customer questions |
| 800-171 Rev 2 column, if needed | Your own mapping, labelled, for CMMC | US work |
| Parameter values | Your organisation-defined parameters, matched to 05-138 evidence | Consistency |
| Gap note | Where 800-171 is thin and 05-138 covers it | Customer explanations |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Basis | NIST used where a contract requires it | NIST used because it sounds serious |
| Choice | 800-171, already tailored | 800-53, untailored |
| Structure | A column on the 05-138 register | A separate NIST programme |
| Revisions | Rev 3 for MOD mapping, Rev 2 where CMMC needs it, both labelled | One revision assumed to fit all |
| Gaps | Resilience covered from 05-138 | Assumed covered by 800-171 |

## The trap

The first trap is treating 800-171 as the record. It isn't, for a UK defence supplier. DCC certifies 05-138. 800-171 is a mapped reference, however familiar it feels.

The second is the scope shrink. 800-171 thinks in CUI systems. 05-138 thinks in businesses. If your team learned on 800-171, they'll want to draw a tight box. That fails DCC ([Chapter 7](07-scoping.md)).

The third is assuming the CMMC revision. CMMC and the MOD mapping use different revisions at the time of writing. Check which one each customer needs, and expect it to change.

## For bid managers

If an ITT asks for NIST, ask which document and which revision. If it says 800-53 without a baseline, suggest 800-171 as the tailored version, and raise it as a clarification. If it's a US programme with CUI, expect CMMC, and talk to your security lead before you promise anything.

## A note on frameworks

Recommending 800-171 here is about what to do when NIST is required. It doesn't settle the wider question of what the middle layer of your technical control set should be. Both 800-171 and CIS Controls are reasonable answers, with different strengths, and the book presents both in [Chapter 22](22-building-the-canonical-technical-control-set.md) without picking a winner.

## Aces High corner

> **Notional example.** Aces High Precision, its primes and its US programme are fictional. Any resemblance to a real transatlantic supply chain is because they all look like this.

Prime C, the armoured vehicle prime that once copied its Level 3 onto Aces High's hinge brackets ([Chapter 3](03-how-the-level-is-set.md)), has won a US Army subcontract. It wants Aces High to machine a bracket for it. The drawing is CUI, and Prime C's US contract flows down a CMMC Level 2 requirement.

Rhys, the IT manager, isn't worried. The control register already has an 800-171 column, imported from the MOD mapping ([Chapter 19](19-one-framework-of-record.md)). He filters it, counts the requirements covered, and drafts a response to Prime C showing which 05-138 controls answer which 800-171 requirements.

Prime C's compliance lead replies the next day. The mapping is to Rev 3. CMMC assesses against Rev 2. The requirement numbers don't match, some requirements have been merged or withdrawn between revisions, and Rev 2 has 110 requirements where Rev 3 has 97. Prime C's assessor will want Rev 2.

The finding nobody expected was that the 800-171 column Aces High trusted, because it came from the MOD, was the right revision for the MOD and the wrong one for the US. Same name, same family structure, different numbers.

Rhys doesn't replace the MOD's column. He adds a second, his own, for Rev 2, built from NIST's published material and labelled as Aces High's mapping, not the MOD's. He uses the same evidence for both, and the same organisation-defined parameter values. And he puts a note on the register to check the CMMC revision again before each US bid, because it's expected to move.

Then Bethan, the operations manager, asks the question she always asks. Does the bracket work need Aces High's whole business in CMMC scope, or just the systems that touch the CUI? Rhys starts reading. That one will take longer.

## Checkpoint

- Do you know which contracts genuinely require NIST, and which clause says so?
- Where NIST is required without a tailored baseline, do you propose 800-171?
- Is 800-171 a column on your 05-138 register, not a separate programme?
- Do you know which revision each customer needs, and is each column labelled?
- Have you covered the resilience areas where 800-171 is thin from your 05-138 controls?

If yes, you can speak NIST without adopting it. Next: [building the canonical technical control set](22-building-the-canonical-technical-control-set.md).
