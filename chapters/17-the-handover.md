> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 17: The handover, or the bid team goes to the pub and the promises stay behind

The contract is signed. The bid team has a celebratory drink, writes a lessons-learned note nobody will read, and moves on to the next bid. The delivery team picks up the statement of work. The security team, if it's lucky, gets forwarded the contract with "FYI" in the subject line.

Somewhere in the 300 pages are the sentences the bid team wrote at eleven at night. Some of them are now contract terms. Nobody has told the people who have to keep them.

This chapter is about the handover: turning what you promised into a plan the security team can run and evidence. It's the last chapter of Part 3 and, like the others, it stands on its own.

> **If you've come straight here.** Defence contracts apply the MOD's cyber standard, Def Stan 05-138 issue 4, through contract condition DEFCON 658, usually evidenced by a Defence Cyber Certification (DCC) certificate. Contracts also carry a Security Aspects Letter (SAL) saying what's sensitive, and often incorporate your tender response. Everything in the bid's security section may now be a commitment. Any unfamiliar term is in the [Glossary](29-glossary.md).

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), paras 7 to 9 | You sign to accept the SAL before work begins. It's reviewed at least annually and at every contract amendment. Each contract has its own SAL | Established |
| Same, paras 17, 18, 20 and 34 | Flow down DEFCON 658, DEFCON 660 and the relevant security conditions to subcontractors, and notify the Authority of subcontracts | Established |
| [CSM guidance](https://www.gov.uk/guidance/cyber-security-model) (10 Dec 2026) | A CIP "records an agreed timeline for achieving a required DCC outcome" | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 2.3 | Certify at the highest level across your contracts | Established |
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) v2.2 | Significant changes must be discussed with your certification body. Assessment evidence is retained unchanged for at least three and a half years and must be available to IASME or MOD on request | Established |

None of these sources mentions a "handover". That's the gap. The obligations are clear; the moment when they pass from the people who agreed them to the people who must meet them isn't in any standard. It's yours to design. (Author's view.)

## Think of it like this

You're moving house. The estate agent made promises to the buyer: the boiler was serviced last year, the garden fence is yours, the loft conversion has building regulations approval. The buyer's solicitor wrote them all down. Now you've moved out, and the new owner rings you about the fence.

The estate agent has moved on to the next sale. You're the one with the paperwork, if you kept it.

## What gets handed over

Six kinds of commitment come out of a won bid. Most handovers catch the first two.

| Commitment | Where it lives | Typically missed because |
|---|---|---|
| DCC level and certificate | Contract, DEFCON 658 | Rarely missed |
| CIP milestones | Contract schedule | Owned by the bid team, who've left |
| SAL aspects | The SAL, signed before work begins | Signed by whoever was available |
| Security sentences in the tender response | Incorporated schedule | Nobody reads the response after award |
| Statement of work security asks | Statement of work | Read by delivery, not security |
| Flow-down obligations | Subcontracts you place | Purchasing isn't told the contract needs them |

## What you actually do

```mermaid
flowchart LR
    accDescr: Handover after contract signature, left to right: extract every security commitment, map each to a control, owner and evidence, check for conflicts with other contracts and certification rules, hold a handover meeting with bid, security, delivery and commercial, keep a live commitment register in security, produce evidence as business as usual, and report it to the customer and use it at renewal.
    A["Contract signed"] --> B["Extract every security<br/>commitment, all six kinds"]
    B --> C["Map each to a control,<br/>owner and evidence"]
    C --> D["Check for conflicts<br/>with other contracts and<br/>with certification rules"]
    D --> E["Handover meeting:<br/>bid, security, delivery,<br/>commercial"]
    E --> F["Commitment register<br/>live in security"]
    F --> G["Evidence produced<br/>as business as usual"]
    G --> H["Reported to customer<br/>and used at renewal"]
```

1. **Book the handover before the bid is submitted.** Put a date in the diary for two weeks after expected award, with the bid manager, the security lead, the delivery lead and commercial. If you wait until after award, the bid manager will be on the next bid.

2. **Extract every commitment.** Go through the contract, the SAL, the statement of work and the incorporated tender response. List every sentence that commits you to a security outcome. If the bid team kept a security commitments list ([Chapter 13](13-the-hierarchy-of-requirements.md)), start from that and check it against what was actually signed. The contract may have changed in negotiation.

3. **Map each commitment.** For each: the 05-138 control it relates to (or "contract-specific" if none), the owning role, the evidence that proves it, how often that evidence is produced, and when it's first due.

4. **Look for conflicts.** Compare the new commitments with every other live contract and with your DCC obligations. Two contracts may ask for different things of the same system. A contract may ask you to delete data your certification rules require you to keep. Find these now, not when a customer asks.

5. **Hold the handover meeting.** Walk through the register. The bid manager explains why each commitment was made. The owners accept them, or say now that they can't be met. Anything that can't be met goes to commercial for a contract conversation, early.

6. **Flow down before you place subcontracts.** Give purchasing the DEFCON 658 level, DEFCON 660 and SAL aspects for each subcontract the work needs. Get them into the subcontracts before they're signed.

7. **Make it business as usual.** The register lives with security, not in the bid folder. Evidence is produced as part of normal work. Changes to any commitment go through change control, and significant ones are discussed with your certification body.

8. **Close the loop.** At renewal or rebid, the register is the evidence of what you promised and what you delivered. A bid team that can say "we committed to these twelve things and here's the proof we did them" has a better answer than any adjective.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Commitment register | Every security commitment, with source, control, owner, evidence, frequency and due date | Security team's plan, customer reporting |
| Conflict log | Clashes between contracts, or with certification rules, and how each was resolved | Commercial, certification body |
| Handover record | Who attended, what was accepted, what went to commercial | Audit trail |
| Flow-down pack | The conditions each subcontract must carry | Purchasing |
| CIP tracker | Milestones from any CIP, with status | Customer reporting, certification planning |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Timing | Handover booked before submission | Contract forwarded "FYI" |
| Coverage | All six kinds of commitment | DCC level only |
| Mapping | Control, owner, evidence, frequency, due date | A list of sentences |
| Conflicts | Checked against other contracts and certification rules | Found by the customer |
| Ownership | Owners accept in the meeting | "Security will pick it up" |
| Afterlife | Register used at renewal and rebid | Bid folder archived |

## The trap

The first trap is the missing bid manager. The handover is scheduled for after award. By then the bid manager is three weeks into the next bid and sends apologies. Nobody else knows why the response promised a quarterly security report to the customer. Book it before submission.

The second is the negotiated contract. The bid team's commitments list reflects what was submitted. Negotiation changed three clauses and added a schedule. Hand over what was signed, not what was sent.

The third is the conflict nobody looked for. Each contract, read on its own, is fine. Read together, they ask for incompatible things. Or a contract asks for something your certification rules forbid. Neither the customer nor the certification body will spot this for you.

## For bid managers

Your bid isn't finished at submission. It's finished at handover. Three things make that easy:

- Keep a security commitments list as you write the bid, not after.
- Book the handover meeting before you submit.
- Turn up, and explain why you wrote what you wrote.

The security team that receives a clear handover is also the team that will help you write the next bid. That's not a coincidence.

## A note on frameworks

The commitment register maps to Def Stan 05-138 issue 4 control IDs, because that's what DCC assesses. If the contract also names NIST SP 800-171, CIS Controls or another framework, map those commitments to 05-138 first, then note the other reference. One register, one framework of record, several views.

## Aces High corner

> **Notional example.** Aces High Precision, its contracts and its evidence pack are fictional. The hash is also fictional, which is a relief to everyone, especially the hash.

After the discovery in [Chapter 13](13-the-hierarchy-of-requirements.md), that two live contracts had been promising UK-only data and a SOC for over a year, Bethan, the operations manager, decides Aces High will do the handover it never did. Not just for the Mk 3 bid, but retrospectively, for all six live contracts.

Gethin, the bid manager, and Rhys, the IT manager, spend two days with the contract files. They extract 41 security commitments across the six contracts. Twelve are duplicates of each other. Nine are already covered by the DCC certificate. Sixteen are specific and measurable, and Rhys can evidence them. The two borrowed paragraphs from Chapter 13 are already with the customers for correction.

That leaves two. They don't conflict with Aces High's policies. They conflict with DCC.

Contract 5 is a direct MOD contract for test fixtures. Its terms require all MOD-supplied drawings to be returned or deleted within 30 days of contract end, with a deletion statement. Reasonable, and standard.

Rhys looks at the DCC evidence pack from the Level 2 assessment ([Chapter 9](09-assessment-day.md)). To show how drawings are controlled, the team had included screenshots of the drawing portal, and the portal screenshots show three of the MOD test-fixture drawings, legible. The pack was sealed with a SHA-256 hash and must be kept unchanged for three and a half years. Contract 5 ends in eleven months.

One rule says delete. The other says keep, untouched, or the hash no longer matches.

The finding nobody expected was that the conflict wasn't between two contracts, or between a contract and a policy. It was between a contract and the certification that proves the contract's own cyber requirement is met. Nobody had thought of the evidence pack as somewhere customer data could live.

Rhys doesn't try to solve it alone. He writes to CB two, the certification body, and to the MOD delivery team for contract 5, explaining the conflict and asking how they'd like it handled. (Assumption: there's no published rule for this. Ask both, and keep the answers.) Then he changes the process. From now on, evidence that shows customer information is redacted before it goes in the pack, and the evidence index records that it was. The pack for the Level 3 assessment will be the first one built that way.

The commitment register goes live with 29 entries. Every one has an owner who's sat in a room and said yes.

## Checkpoint

- Is the handover booked before the bid is submitted?
- Does it cover all six kinds of commitment, from what was signed rather than what was sent?
- Is each commitment mapped to a control, an owner, evidence, a frequency and a due date?
- Have you checked for conflicts with other contracts and with your certification rules, including what's in your evidence pack?
- Do owners accept their commitments in the meeting, with anything unmeetable sent to commercial?
- Does the register live with security and get used at renewal?

If yes, your bid promises have become a plan. That's the end of Part 3. Part 4 is the author's view on frameworks and the technical control set, and starts with [two strands](18-two-strands.md).
