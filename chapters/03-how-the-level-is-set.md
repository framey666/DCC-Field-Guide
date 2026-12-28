> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 3: How the level is set, or the road sets the speed limit, not your car

Your managing director has been to a conference. They've come back with a lanyard, a tote bag and a firm view that the company should be "DCC Level 3, because that's the top one". Meanwhile a prime has sent you a subcontract at Level 3 for some brackets you've been making for six years without anyone mentioning cyber at all. And the one contract you think really matters still quotes a profile called "Moderate".

Everybody has an opinion about your level. Very few of them are the person who sets it.

This chapter is about who does, from what, and when it changes. It also covers the part most guidance skips: what you can do when the level you've been given looks wrong, in either direction.

[Secure by Design, Chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/05-supply-chain/) already covers the level table, the inputs the Risk Assessment considers, and why OFFICIAL-SENSITIVE doesn't mean Level 2. Read that section first if you haven't. This chapter picks up where it stops.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clause 2.1 | The CSM Risk Assessment process assigns the Cyber Risk Profile | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 1.4 | The assigned level, "not an organisation's internal cyber risk assessment", defines the minimum controls | Established |
| Same, para 2.3 | A supplier with contracts at different levels must hold certification at the highest; a higher level satisfies all lower ones | Established |
| [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf), para 7 | The commensurate levels table: DCC at Level N satisfies any requirement at N or below | Established |
| [Cyber Security Model guidance](https://www.gov.uk/guidance/cyber-security-model) | Where DCC is required, the level is identified in procurement or contract documents. A Cyber Improvement Plan may be considered, at the buyer's discretion | Established, at the time of writing |
| [Cyber Improvement Plan template](https://www.gov.uk/government/publications/cyber-improvement-plan-cip) for CSM v4 (MOD, July 2026) | Asks for the level required, the level you hold, the level you'll reach and by what date, with interim levels and dates if you need them. It has no field for the individual gaps. The format must not be changed | Established, at the time of writing |
| [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), paras 9 and 11 | Suppliers get an updated CSM v4 level and RAR before each anniversary; ask the Delivery Team for one if not, or for a new Risk Assessment ahead of renewal or for a subcontract | Established |
| [DCPP Industry Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide) (2018), paras 18, 19, 26, 31 and 34 | The prime assesses each subcontract; the profile usually falls down the chain; a High prime doesn't make a High subcontract; material change or a change of supplier means a new assessment and a contract amendment | Established for issue 3. Author's view: the logic still holds under issue 4, but check the current DEFCON 658 edition |
| Defence Digital blog, [May 2026](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/) and [July 2026](https://defencedigital.blog.gov.uk/2026/07/13/building-cyber-resilience-in-the-uk-one-step-at-a-time/) | MOD asked all industry partners to reach DCC Level 0 by 31 December 2026 | Established as a request. That it isn't binding on its own is an assumption: neither post cites an ISN or a contract condition |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 1.6 | Level 0 is "anticipated" to become a baseline requirement for defence suppliers | Established as an expectation. No date given |

How the Risk Assessment turns its answers into a level is not published. You can see the inputs; you can't see the weights. That's the single most important fact in this chapter, because it decides what kind of conversation you can have about a level you disagree with.

## Think of it like this

The road sets the speed limit. Not your car, not your driving, and not how important your trip is.

A sports car on a 30 road still does 30. A tired old van on the motorway is still expected to manage 50 without holding everyone up. And if the council turns your lane into a school zone, the limit drops whether you like it or not, and the sign goes up before anyone asks you.

The contract is the road. Your organisation is the car. DCC is your car's rating: it says how fast the car can safely go. The rating has to be at least the limit on the fastest road you drive. It can be higher, and plenty of people buy more car than they need. But no rating changes the sign.

## Who sets it, and from what

```mermaid
flowchart TB
    accDescr: How levels cascade down the supply chain. The MOD buyer's risk assessment sets the prime contract at Level 2. The prime then becomes the Authority and sets a level for each subcontract: A at Level 2, B at Level 1, C at Level 0. Subcontract A does the same one tier down, setting Level 1. Your floor is the highest level across all your contracts.
    MOD["MOD buyer<br/>(the Authority)"] -- "Risk Assessment<br/>on the prime contract" --> P["Prime<br/>contract at Level 2"]
    P -- "Prime is now the Authority:<br/>new Risk Assessment per subcontract" --> S1["Subcontract A<br/>Level 2"]
    P --> S2["Subcontract B<br/>Level 1"]
    P --> S3["Subcontract C<br/>Level 0"]
    S1 -- "Same again,<br/>one tier down" --> T["Tier three<br/>Level 1"]
    FLOOR["Your floor:<br/>highest level across<br/>all your contracts"]
    S1 -.-> FLOOR
    S2 -.-> FLOOR
```

Three facts, all established, do most of the work.

The level is about the contract, not you. The Risk Assessment asks about the work. The published workflow summarised in Secure by Design lists its inputs: what information is involved, how attractive a target the contract is, the impact of a loss, the highest classification, and the volume of personal data. It doesn't ask how good your security is. That's what DCC answers.

Whoever places the contract runs the assessment. For a contract with MOD, that's the MOD buyer. For a subcontract, it's the prime. Your prime is "the Authority" for your subcontract, in the 2018 guide's language and in ISN 2026/04's (see [Chapter 2](02-translating-mod-language.md)).

Your floor is the highest level across all your contracts. One certificate covers every contract at that level or below. Under ISN 2026/01 Annex A para 2.3, you must hold the highest level you're contracted for. So your floor is set by your most demanding contract, and every new contract can raise it.

There is one ask that didn't come from a contract. In 2026 MOD [asked all industry partners](https://defencedigital.blog.gov.uk/2026/07/13/building-cyber-resilience-in-the-uk-one-step-at-a-time/) to reach Level 0 by 31 December that year, whatever their contracts said. The contract still sets the level you're obliged to meet; the request, as far as I can tell, obliges nobody (assumption). But ISN 2026/01 expects Level 0 to become a baseline requirement, so treat it as the least you should hold if you want defence work, even where no contract names a level (author's view). If you hold Level 1 or above, you've already covered it. If you hold nothing, start there, whichever side of the date you're reading this. Check the current position before you rely on this.

## When it changes

| Trigger | What happens | Source |
|---|---|---|
| Contract anniversary | You should get a CSM v4 level and RAR beforehand. If you don't, ask | [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), para 9 |
| Material change to the requirement | The Authority re-runs the Risk Assessment; a new level means a formal contract amendment | [Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide), paras 19 and 31 |
| Change of subcontractor | New Risk Assessment for the new supplier | Same, para 34 |
| Contract still on an issue 3 profile | Ask for a v4 RAR. Old profiles don't translate | ISN 2025/07, para 9; [Chapter 5](05-issue-3-to-issue-4.md) |
| New tender | A new level, which may be above your current certificate | [CSM guidance](https://www.gov.uk/guidance/cyber-security-model) |

The last row is the one that catches people. Your current contracts set today's floor. Your pipeline sets next year's.

## When the level looks wrong

Because the scoring isn't published, you can't argue that the assessor added up the numbers wrongly. You can argue that the inputs were wrong. That is a narrower conversation, and a much more productive one.

| Situation | What you can do | What you can't do |
|---|---|---|
| Level looks too high | Ask for the RAR and the reasoning. Check the inputs: is the information, volume or impact what the Risk Assessment assumed? If the prime set it, ask whether they ran a fresh assessment or copied their own level down | Argue from your own internal risk assessment. ISN 2026/01 Annex A para 1.4 rules that out explicitly |
| Level looks too low | Say so. You can always certify higher; a higher certificate satisfies the lower requirement (ISN 2026/02 para 7) | Expect a lower level to cover risks you know are there. The level is a minimum, not a ceiling |
| You can't meet the level by contract start | Propose a Cyber Improvement Plan with dates | Assume one will be accepted. It's at the buyer's discretion |
| A specific control can't apply to you | Document it and flag it to the Authority at bid time, or as soon as you find out | Leave it for the assessor to discover. Def Stan 05-138 issue 4 clause 2.5 expects you to raise it |
| Contract is still on an old profile | Ask for a v4 level | Pick the nearest v4 level yourself |

A worked phrase that tends to land well with a prime: "Could you confirm the Risk Assessment Reference for this subcontract, and whether it was assessed separately from the prime contract?" It isn't a complaint. It's a request for the paperwork, and it often turns up a copy-and-paste.

> **Myth: "We should ask for the lowest level we can get away with."** The level is a minimum for one contract. Your certificate has to cover every contract, including the ones you haven't won yet. Arguing a Level 2 down to Level 1 saves nothing if next year's bid needs Level 2. Get the level right, not low.

## What you actually do

**1. Collect a CSM v4 level and RAR for every contract.** Ask the Delivery Team, or your prime, for any you're missing. Record them in the assurance register.

**2. Name the Authority for each one.** For subcontracts, that's the prime. Questions about the level go to whoever ran the Risk Assessment.

**3. Read each level against what the contract involves.** Does the level fit the information, the volume and the impact? A big gap either way is worth a polite question.

**4. Query any level that looks copied.** If a prime has given you their own level for a small subcontract, ask whether the subcontract was assessed separately.

**5. Find your floor.** The highest level across all current contracts, with the contract that sets it.

**6. Look at the pipeline.** Ask your bid team and your primes what levels are coming. The highest level you expect in the next 18 months is the level you should be planning for, and possibly certifying at. Whether to go higher still is commercial ([Chapter 16](16-choosing-the-level.md)).

**7. Decide whether you need a CIP.** If a contract starts before you can certify at its level, prepare a Cyber Improvement Plan with honest dates, and agree it with the buyer. The [MOD's template](https://www.gov.uk/government/publications/cyber-improvement-plan-cip) asks which level you'll reach and when, not which controls you're missing. Keep the gap list anyway, because it's the only way to know whether the date is true, and the buyer can ask for information on progress. Under the template's terms, once a date passes the buyer has its full contractual rights back.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Level register | Per contract: CSM v4 level, RAR, Authority, date assessed, next anniversary | Assurance register, Chapter 12 |
| Level floor statement | The highest current level, and the contract that sets it | Scoping in Chapter 7, the DCC application |
| Pipeline forecast | Expected levels for bids in the next 18 months | Level decision, Chapter 16 |
| Level queries | Questions raised about levels, with answers | Contract file |
| Cyber Improvement Plan | If needed: the level you'll reach and by when, with any interim levels, on the MOD template. The gaps and their owners stay in your own plan | Contract schedule, Chapter 10 |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Levels | Every contract has a v4 level and RAR, with its source | "Most of them are about Level 2" |
| Authority | Each subcontract's level traced to the prime's own Risk Assessment | "The prime said Level 3, so we're Level 3" |
| Floor | One level, one named contract, one date | "Level 3. The MD wants Level 3" |
| Pipeline | Next 18 months of levels known, from bids and primes | Finding out at tender |
| Disagreements | Raised as questions about inputs, with answers on file | Argued from your own risk register |

## The trap

The first trap is the copied level. A prime holds a Level 2 or Level 3 contract and, to save time, gives every subcontract the same level. A small machine shop making brackets is suddenly asked for the same organisational security as the prime. The fix is to ask, politely, whether the subcontract was assessed. Often the honest answer is "no", and a fresh assessment produces something proportionate. Sometimes it doesn't, and that's useful to know too.

The second is aiming at the level you'd like. The company decides on a level for the brochure, certifies at it, and then discovers the next contract needs one higher. Or it aims high, falls short, and holds nothing at all while it fixes the gaps. Aim at your floor and your pipeline first. Ambition can follow, and [Chapter 16](16-choosing-the-level.md) argues for it on its merits.

The third is the forgotten anniversary. A contract signed under an issue 3 profile is still running. Nobody has asked for a v4 level, so nobody knows whether it's now Level 1 or Level 2. Then the anniversary arrives, a v4 RAR turns up at Level 2, and the floor moves under your feet with weeks to spare.

## For bid managers

The contract sets the level. The supplier doesn't, and neither does the classification. Your job at tender is to find the stated level, check it against your current certificate, and flag any gap the day the pack arrives.

If you're subcontracting, you are now the Authority. You run a Risk Assessment for each subcontract, rather than copying your own level down. A proportionate level widens your pool of subcontractors; a copied one shrinks it to the firms who can afford your security.

If your certificate is below the level the bid needs, say so, and offer a Cyber Improvement Plan with dates. The buyer decides whether to accept it, but a plan with dates is a better answer than silence.

## A note on frameworks

There's nothing to map here. The level is set by MOD's Cyber Security Model and expressed in Def Stan 05-138 issue 4, which is the framework of record. NIST SP 800-53 has its own way of setting a baseline, through FIPS 199 categorisation of a system, and people sometimes try to read one across to the other. They answer different questions: NIST rates the impact of one system, the CSM rates a supplier against a contract. The rough crosswalk in the [appendix](28-appendix-800-53-crosswalk.md) is labelled unofficial for that reason.

## Aces High corner

> **Notional example.** Aces High Precision, its primes, its pipeline and its cavalry horse are fictional. The managing director's lanyard is entirely plausible.

With v4 RARs now in hand for most contracts, Bethan rebuilds the register.

| Contract | Customer | Authority | v4 level | Note |
|---|---|---|---|---|
| 1. Mk 2 Pony fetlock joints | Prime A | Prime A | Level 2 | Reassessed from "Moderate" in Chapter 2 |
| 2. Drone motor mounts | Prime B | Prime B | Level 1 | |
| 3. Drone motor mounts, spares | Prime B | Prime B | Level 1 | |
| 4. Armoured vehicle hinge brackets | Prime C | Prime C | Level 3 | See below |
| 5. Test fixtures | MOD direct | MOD | Level 1 | |
| 6. Workshop consumables | MOD direct | MOD | Level 0 | |

Contract 4 sets the floor at Level 3. It's for hinge brackets: steel, unremarkable, drawn from a public specification, made on a manual mill nowhere near Dai. Bethan sends Prime C the worked phrase from this chapter. Prime C's reply, after a pause, confirms that the subcontract "inherited the prime contract's level". A fresh Risk Assessment comes back at Level 1.

So the floor is Level 2, set by the Pony fetlocks. That would be the end of it, except for step 6.

Prime A, asked about the pipeline, mentions that the Army has started work on the Mk 3 Mechanical Pony. The Mk 3 has a gait controller, an onboard maintenance log and, according to the requirement, "situational awareness". Prime A's own contract is expected at Level 3, and the fetlock subcontract, which now includes sensor housings with embedded firmware, is expected to follow. Tender in about fourteen months.

| | Level | Source |
|---|---|---|
| Floor today | Level 2 | Contract 1 |
| Floor in 14 months, if the Mk 3 bid goes ahead | Level 3 | Prime A's pipeline |
| Managing director's preference | Level 3 | A conference |

The finding nobody expected was that the managing director was right, for the wrong reason. The Level 3 in the register was a copying error. The real Level 3 was a contract that didn't exist yet. Aces High decides to aim for Level 3. Whether it gets there first time is the subject of [Example B](24-example-b-standalone-certification.md).

## Checkpoint

- Does every contract have a CSM v4 level and RAR on file, with the Authority named?
- Have you asked whether each subcontract level was assessed, rather than inherited?
- Can you name the contract that sets your floor today?
- Do you know the levels your pipeline will need in the next 18 months?
- If you'll be short at contract start, do you have a Cyber Improvement Plan with dates?

If yes, you know what level you need and why. Next: [Def Stan 05-138 issue 4 underneath](04-def-stan-05-138-issue-4.md), which is what that level actually asks of you.
