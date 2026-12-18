> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

> **This appendix is the author's view.** It isn't an official mapping, and no official mapping between 800-53 baselines and DCC levels exists. Use it for orientation, never as evidence.

# Appendix: A rough crosswalk of 800-53 baselines to the Cyber Security Model

This appendix is for one reader: an organisation already running NIST SP 800-53 that now needs DCC. You want to know roughly where you stand. You also, in my view, want to move off 800-53 as your working framework ([Chapter 20](20-why-we-follow-800-53-says-nothing.md)). This gives you a starting orientation and a migration route.

The bands are rough on purpose. A control-by-control crosswalk would be more precise, take months, and sit unused. If it's difficult, it won't get done. So start with the quick wins, each a week or less:

| Quick win | Why it pays first |
|---|---|
| Build the 148-row 05-138 register and drop your existing 800-53 control IDs into it where they obviously fit | Shows you most of what you already have, in DCC's language |
| Check that your Cyber Essentials Plus scope matches your DCC scope | Often the cheapest gap to close, and a condition at Levels 2 and 3 |
| Check the scope of the evidence you already hold | 800-53 evidence is scoped to a system boundary; DCC wants the business |

## Why it can only be rough

The two systems answer different questions.

| | NIST SP 800-53B baselines | Cyber Security Model and DCC levels |
|---|---|---|
| What's rated | One system, by the impact of losing its confidentiality, integrity or availability (FIPS 199) | One supplier, against one contract, by the MOD's Risk Assessment |
| Scope | The system's authorisation boundary | The supplier's business-critical operations across the legal entity |
| Output | A starting baseline to tailor | A level, with a fixed control set |
| Who decides | The system owner, through the Risk Management Framework | The buyer, through the Cyber Security Model |

Sources: [NIST SP 800-53B](https://csrc.nist.gov/news/2020/control-baselines-nist-publishes-sp-800-53b); [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A. Established.

So a Moderate system can sit inside a Level 1 supplier, and a Level 3 supplier can run Low systems. What follows compares the *depth of controls* each tends to imply, not the systems or suppliers themselves.

## The one firm anchor

There's one link with evidence behind it. NIST SP 800-171 Rev 3 is built from the 800-53B Moderate baseline, tailored through a published overlay ([NIST FAQ](https://csrc.nist.gov/files/projects/protecting-controlled-unclassified-information/documents/FAQ/FAQ-SP800-171R3-171AR3.pdf)). The MOD's [mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) maps 124 of the 148 05-138 controls to 800-171 Rev 3. That chain, 05-138 to 800-171 to 800-53 Moderate, supports placing Level 2 near Moderate. (Established links; the inference is mine.)

Everything else in the table is judgement.

## The crosswalk

| 800-53B baseline | Approximate count | Old CSM profile (issue 3, legacy) | DCC level (issue 4) | Confidence |
|---|---|---|---|---|
| None, or below Low | n/a | Very Low (Cyber Essentials) | Level 0 | Judgement. Level 0 is three controls: Cyber Essentials, UK GDPR and resilient networks |
| Low | about 149 | Low | Level 1 | Judgement. Level 1's 101 controls are broader than Low in governance, people and supply chain, thinner in some technical areas |
| Moderate | about 287 | Moderate | Level 2 | Anchored, through 800-171 Rev 3 |
| Moderate plus selected High enhancements | n/a | High | Level 3 | Judgement. Level 3 adds threat intelligence, automated enforcement and discovery, integrity verification, continuous monitoring and redundancy (1204, 2209, 2415, 2425, 3102, 4202). It doesn't bring in High's broad availability and contingency enhancements |
| High, in full | about 370 | No equivalent | No equivalent | No DCC level asks for High's full breadth |
| Privacy | about 96 | No equivalent | Partly: 2314 (UK GDPR) and the personal data controls | Judgement. DCC isn't a privacy framework |

Baseline counts are approximate, from a secondary source ([Secureframe](https://secureframe.com/hub/nist-800-53/baselines)); verify against 800-53B. Level counts and control IDs are from [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), Table 1.

Two warnings on reading it.

**Don't read across the middle columns.** The table puts old profiles and new levels on the same row only because they sit at similar depth. There's no conversion from an issue 3 profile to an issue 4 level ([Chapter 5](05-issue-3-to-issue-4.md)). Your level comes from a fresh Risk Assessment.

**Meeting the baseline isn't meeting the level.** A full Moderate implementation, scoped to one system, won't pass a Level 2 DCC assessment. DCC needs the 05-138 controls, evidenced across the whole business scope, with Cyber Essentials Plus and the other controls 800-53 doesn't frame the same way.

## The migration route

If you're on 800-53 today, my advice is to make every effort to move off it as your working framework. There are two routes.

| Route | What it means | Choose it when |
|---|---|---|
| Custom baseline from 800-53B | Pick Low, Moderate or High from 800-53B as a starting point. Tailor it properly: remove controls that answer no risk, add what your threats need, one line per decision | You genuinely need 800-53, for example for US federal authorisation, and have the people to do the tailoring and keep it current |
| Move to 800-171 | Use 800-171 as your NIST reference: a fixed set, already tailored from Moderate, with no categorisation step | NIST is required but you aren't a US federal system owner. This is most suppliers |

If NIST is genuinely mandated, move to 800-171 ([Chapter 21](21-if-you-want-nist-use-800-171.md)). Naming 800-171 here doesn't settle the wider middle-layer choice between 800-171 and CIS Controls ([Chapter 22](22-building-the-canonical-technical-control-set.md)). It's the answer to a narrower question: what to do with an existing 800-53 programme when NIST must stay.

Either way, the steps are the same.

1. **Make 05-138 the record.** Build the 148-row register from the standard ([Chapter 19](19-one-framework-of-record.md)).
2. **Map your existing 800-53 controls to it.** Go through 800-171 where you can, using the MOD mapping, and record your own mapping where you can't.
3. **Find what 800-53 covered that 05-138 doesn't need.** Those controls may still answer real risks. Keep them if they do, with a line saying which risk. Retire them if they don't.
4. **Find what 05-138 needs that 800-53 didn't give you.** Usually scope, governance, people and supply chain, plus Cyber Essentials Plus. These are your DCC gaps.
5. **Keep the evidence.** Much of your 800-53 evidence will still serve. Re-point it to the 05-138 rows, and check its scope matches your DCC scope.

## What this appendix is not

It isn't a mapping you can show an assessor. It isn't endorsed by NIST, the MOD or IASME. It won't tell you your DCC level: only the buyer's Risk Assessment does that. It's a way to read one system in the language of another while you move.
