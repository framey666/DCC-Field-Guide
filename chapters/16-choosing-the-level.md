> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 16: Choosing the level, or Level 3 is a fine thing to buy if something pays for it

The managing director has been to a conference. A competitor's stand had "DCC Level 3" in letters a foot high. On the train home, a decision was made. On Monday, the bid team is told that from now on, every bid will say Level 3, and could security please arrange it.

That's a legitimate commercial choice. A higher level can open doors, reassure a prime and look good in a market where few firms have it. But it isn't free, it isn't quick, and the contract, not the conference, decides what you actually need. This chapter is about making the choice with the numbers in front of you.

Like the rest of Part 3, it's written to stand alone.

> **If you've come straight here.** Defence Cyber Certification (DCC) has four levels, 0 to 3. Each defence contract has a required level, set by the buyer's risk assessment. A certificate at that level or higher satisfies the requirement. Level 3 is the highest and has the hardest pass mark: every control must be fully met. Any unfamiliar term is in the [Glossary](29-glossary.md).

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [CSM guidance](https://www.gov.uk/guidance/cyber-security-model) (10 Dec 2026) | Where DCC is required, the level is identified in procurement or contract documents. A Cyber Improvement Plan (CIP) may be considered, at the buyer's discretion, where you don't yet hold it | Established |
| [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf), paras 5 to 7 | A certificate at the required level or higher is "fully compliant". The table is compliant or not compliant; it doesn't grade by how far above the requirement you are | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 2.3 | A supplier with contracts at different levels certifies at the highest | Established |
| [Defence Digital blog](https://defencedigital.blog.gov.uk/2026/07/13/building-cyber-resilience-in-the-uk-one-step-at-a-time/), July 2026 | MOD asked all industry partners to reach DCC Level 0 by 31 December 2026 | Established as a request. That it isn't binding on its own is an assumption |
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) v2.2 | Levels 1 and 2 need 80% of the points in each objective with no control at zero. Level 3 needs every control fully met, and is reached only through a combined Level 2 and 3 assessment; if you fall short, you get Level 2 only if you've met the Level 2 bar | Established |
| [DCC Process Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Process-Guide.pdf) v1.4 | Certificates last three years, with annual attestation | Established |
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), Table 1 | Level 3 adds six controls to Level 2 and replaces one: 1204, 2209, 2415, 2425, 3102 and 4202, with 3102 replacing 3101 | Established |

Read the second row with the bid in mind. Under ISN 2026/02, a Level 3 certificate on a Level 2 contract is compliant, exactly as a Level 2 certificate is. Whether a buyer's marking scheme gives extra credit for the higher level is up to the buyer. (Assumption: most treat it as pass or fail. Read the marking scheme.)

## Think of it like this

You're buying a van for the business. The jobs you've won need a medium van. One job you're bidding for next year needs a large one. A large van looks impressive on the drive. It also costs more to insure, more to fuel and more to service, every month, whether that big job comes in or not.

Buy the large van if the big job pays for it, or if enough other big jobs will. Don't buy it because the neighbour has one.

## Three reasons to choose a level

There are only three honest reasons to hold a particular level. Most firms have a mix.

| Reason | What it means | How strong a reason |
|---|---|---|
| Contract floor | A contract you hold today requires it | Not optional. ISN 2026/01 says certify at the highest level your contracts need |
| Pipeline | A contract you're bidding for, or expect to, will require it | Strong, if the bid is real and the timing works. A CIP may cover the gap |
| Market story | You want the higher level to stand out, reassure primes or enter new markets | Legitimate, but rarely scored. Must be paid for from margin, not from a contract |

Source for the first column: the author's framing. The strength column is the author's view.

Level 0 is the exception, because you don't need a reason of your own. MOD has asked every supplier to hold it, and [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf) (Annex A para 1.6) anticipates it becoming a baseline requirement. It's three controls, one of which is Cyber Essentials. If you hold no certificate at all, get Level 0 before you argue about Level 3 (author's view). Any higher certificate already covers it.

## What Level 3 actually costs

The cost of a level has three parts, and only one of them happens once.

| Cost | When | What drives it |
|---|---|---|
| Getting there | Once, before the assessment | Closing partials, building the six Level 3 controls, fixing anything legacy |
| Proving it | Every three years, plus annual attestation | Assessment fees, staff time, evidence collection |
| Staying there | Every year, for as long as you hold it | Services that keep the six controls true: 24x7 monitoring, threat intelligence, automated discovery and integrity tools, redundant links |

For most suppliers the third line is the largest over time, because the Level 3 controls are mostly services. Continuous monitoring (3102) usually means paying someone to watch at 3 a.m. (Author's view, by inspection of the controls. IASME says 3102 doesn't necessarily require a staffed 24x7 SOC, but most suppliers without their own round-the-clock team will buy a managed service.)

And because of ISN 2026/01, once you win a contract at Level 3, you hold Level 3 across the whole organisation for as long as that contract runs. The running cost isn't for three years. It's for the life of the contract.

## What you actually do

```mermaid
flowchart TD
    accDescr: Choosing the level. The highest level you hold on current contracts is your floor. List pipeline bids and their expected levels. If none needs more than the floor, hold it, and cost any marketing case separately. If one does, cost getting there, proving it and staying there, and compare that with the margin of the contracts that need it. If they pay for it, certify before the bid or bid with a dated CIP. If only once won, bid with a CIP and commit running costs on award. If they don't, don't bid at that level, or treat it knowingly as investment.
    A["List contracts held and their levels"] --> B["Highest level held = floor"]
    B --> C["List pipeline bids with expected levels and dates"]
    C --> D{"Pipeline needs a<br/>higher level than the floor?"}
    D -- No --> E["Hold the floor.<br/>Market story? Cost it separately"]
    D -- Yes --> F["Cost the higher level:<br/>get there, prove it, stay there"]
    F --> G["Compare with the margin<br/>of the contracts that need it"]
    G --> H{"Do they pay for it?"}
    H -- Yes --> I["Certify before the bid,<br/>or bid with a dated CIP"]
    H -- "Only if won" --> J["Bid with a CIP.<br/>Commit running costs on award"]
    H -- No --> K["Don't bid at that level,<br/>or treat it as investment, knowingly"]
```

1. **Find your floor.** List every contract you hold and its required level. The highest is your floor. That's not a choice. If no contract names a level, use Level 0.

2. **Look at the pipeline, honestly.** List bids you'll submit in the next 18 months and the levels they're expected to need. Discount the ones you're unlikely to win.

3. **Cost the next level up in all three parts.** Ask your security lead for the one-off cost, the assessment cost and the annual running cost. Insist on the annual figure. It's the one that's usually missing.

4. **Compare it with the margin it protects.** Multiply the annual running cost by the length of the contract that needs the level. Compare it with that contract's expected margin. This is the number the board should see.

5. **Check the marking scheme.** If the ITT treats cyber as pass or fail at the required level, a higher certificate earns nothing extra in that bid. If it scores higher levels, note how much.

6. **Choose the route.** Certify before the bid if the contracts pay for it and the timing works. Bid with a dated CIP if the ITT allows one and the cost only makes sense on award. Walk away, or treat the cost as a deliberate investment, if neither applies.

7. **Plan the exit.** If the contract that needed the higher level ends, you can drop back at renewal and stop paying for the services that only that level needed. Write down which services those are.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Level register | Contracts held, required levels, floor | Every bid, certification planning |
| Pipeline view | Expected bids, levels and dates, with likelihood | Level decision |
| Three-part cost | Get there, prove it, stay there, for each level above the floor | Board paper, bid cost model |
| Level decision paper | The comparison of cost and margin, and the chosen route | Board, bid team, security |
| Exit list | Services needed only for the higher level | Renewal planning |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Basis | Contracts and pipeline, with margin | A competitor's stand |
| Cost | Three parts, including annual running cost | One-off project cost only |
| Horizon | Life of the contract that needs the level | The three-year certificate |
| Route | Certify, CIP or walk away, chosen deliberately | "Every bid says Level 3" |
| Exit | Known services to stop if the need ends | Costs that never go away |

## The trap

The first trap is pricing Level 3 as a project. The one-off costs go in a business case, the project closes, and the annual services land in someone's overheads, unloved. Two years later finance cancels the threat intelligence feed to save money and the organisation quietly stops meeting a Level 3 control.

The second is the market story with no market. Saying "Level 3" in every bid feels like an advantage. If the marking schemes treat cyber as pass or fail, it isn't one, and you're paying every year for a line on a stand.

The third is the reverse: refusing to look beyond the floor. If a large bid in 14 months needs Level 3, and the assessment and remediation take most of that time, waiting for the ITT means bidding with a CIP against competitors who started earlier.

## For bid managers

At bid qualification, ask three questions:

- What level does this ITT require, and does it allow a CIP?
- Does the marking scheme give any credit for a higher level than required?
- If this bid needs a higher level than we hold, has the annual running cost, for the life of the contract, gone into the bid cost model?

If the answer to the third is no, the bid's margin is overstated.

## A note on frameworks

Levels exist only in Def Stan 05-138 issue 4 and DCC. NIST SP 800-171 has no levels. CIS Controls has Implementation Groups (IG1 to IG3), which size the safeguards to the organisation, but they don't map neatly to DCC levels and no customer will accept an IG in place of a DCC level (author's view). Don't try to read one across to the other in a bid.

## Aces High corner

> **Notional example.** Aces High Precision, its margins and its managing director are fictional. The figures are illustrative. The conference was real, in the sense that there is always a conference.

Aces High holds Level 2. The managing director wants Level 3, and has since a conference two years ago. Gethin, the bid manager, has the Mk 3 Mechanical Pony ITT from Prime A, which asks for Level 3 or Level 2 with a twelve-month CIP. Bethan, the operations manager, has the costs from the Level 3 work ([Chapter 10](10-the-last-mile-to-level-3.md)).

They build the decision paper together. First, the floor: Level 2, from the Mk 2 Pony contract. Then the pipeline: the Mk 3, and nothing else above Level 2 in the next two years that anyone believes in.

Then the three-part cost. Gethin is careful to separate what Aces High already pays for at Level 2. The managed monitoring service is already running, and the Dai retrofit has been approved anyway because the machine's vulnerabilities are a real risk whatever the level. What's left is what Level 3 alone adds.

| Level 3 only | One-off | Annual |
|---|---|---|
| Threat intelligence | None | £4,000 |
| Automated discovery and integrity monitoring | £6,000 | £7,000 |
| Service account tooling | £3,000 | £1,500 |
| Second internet line | £1,200 | £3,600 |
| Extra assessment effort, averaged per year | None | £3,000 |
| Total | £10,200 | £19,100 |

The Mk 3 subcontract is expected to run eight years. Its notional value is £3.2 million at a 9% margin: about £288,000 over the life of the contract. Level 3, held for those eight years, costs £10,200 plus eight times £19,100: about £163,000.

The Mk 3 would spend more than half its margin keeping Aces High at Level 3.

Then Gethin checks the market story. He pulls the marking schemes from Aces High's last five defence tenders. In all five, cyber is pass or fail at the required level. None gives any credit for a higher one.

The finding nobody expected was that the managing director's reason for Level 3 was worth nothing in scoring, and the contract that actually needed it would only just pay for it. Level 3 wasn't a badge. It was a cost of doing the Mk 3, and a large one.

The board doesn't abandon Level 3. It changes the route. Aces High bids the Mk 3 at Level 2 with a twelve-month CIP, which the ITT allows, and prices the £19,100 a year into the bid. The Level 3 assessment is planned to land inside the CIP window, but the Level 3-only services are contracted only once the Mk 3 is awarded. If the Mk 3 is lost, Aces High stays at Level 2 and spends nothing extra. If it's won, the contract pays for the level it needs.

The managing director asks whether they can still say "Level 3" on the stand at next year's conference. Bethan says yes, if they win.

## Checkpoint

- Do you know your floor, and which contract sets it?
- Does your pipeline view say which bids need a higher level, and when?
- Have you costed the higher level in three parts, including the annual running cost?
- Have you compared that cost, over the life of the contract, with its margin?
- Have you checked whether the marking scheme gives credit for a higher level?
- Do you know which services you'd stop if the need for the higher level ended?

If yes, you've chosen a level for reasons you can defend. Next: [the handover](17-the-handover.md).
