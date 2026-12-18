> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Worked example E: The winning bid, or how to lose on price and win anyway

> **Notional example.** Aces High Precision, Prime A, the rival and the Mk 3 Mechanical Pony are fictional. The marking scheme is fictional. The feeling of opening the award letter is not, and is recommended.

[Example A](23-example-a-the-lost-bid.md) was a bid Aces High lost while being the cheapest. This is the one it won while being the dearest. Same firm, same prime, same security lead, about two years later.

It pulls together Part 3 ([Chapters 13](13-the-hierarchy-of-requirements.md) to [17](17-the-handover.md)) and two chapters from Part 4 ([18](18-two-strands.md) and [20](20-why-we-follow-800-53-says-nothing.md)). If you've read those corners, you know the pieces. This is what they add up to on a scoresheet.

## The situation, in one paragraph

Aces High holds DCC Level 2, with one partially met control (Dai) and a costed plan to close it. Prime A has issued the ITT for the Mk 3 Mechanical Pony: the gait controller's sensor housings, with embedded firmware that reports joint wear. Eight years, notional value £3.2 million, OFFICIAL-SENSITIVE design data. For the first time, Aces High would deliver something with code in it. Gethin, the bid manager who joined after Example A, runs the bid. Bethan owns security, Rhys runs IT, and Owain, a design engineer, writes the firmware.

## Step 1: what the ITT asked

| Item | Detail |
|---|---|
| Cyber gateway | Def Stan 05-138 issue 4 at Level 3, evidenced by a DCC certificate, or Level 2 with a CIP to reach Level 3 within twelve months of award. Pass or fail |
| Product security question | "Describe how you will assure the integrity and security of the firmware from development to installation and through life." 15% of the quality score, scored 0 to 5 |
| Other quality questions | Seven, covering delivery, quality, engineering and social value |
| Quality share | 60% of the total, price 40% |
| Scoring guidance for a 5 | "Specific, measurable commitments, traceable to stated requirements, with named owners and evidence of current capability" |
| Contract precedence | The tender response is incorporated as Schedule 7 |

Two things stand out against Example A. The organisational cyber question has become a gateway: you pass it or you're out, and passing it scores nothing. And there's a second security question, about the product, worth more than the old one was. Gethin spots both in the first hour, because since Example A he reads the marking scheme before anything else.

## Step 2: the clarifications

The statement of work said the firmware "shall be developed in compliance with NIST SP 800-53". Gethin asked which baseline and what the concerns were. The written answer was "Moderate baseline", which is about 287 controls, most of them about organisations, not sensor housings. So he phoned, and reached Prime A's product security engineer. What she actually needed was five things: signed firmware verified at boot, no default or hard-coded credentials, a software bill of materials (SBOM) with each release, a vulnerability reporting route, and a defined patching process for fielded units ([Chapter 20](20-why-we-follow-800-53-says-nothing.md)).

Prime A issued the five as a replacement schedule, to every bidder, a week before the deadline. (Assumption: in a competitive tender, clarifications and their answers are normally shared with all bidders. Check the ITT's rules.)

Gethin raised three other clarifications. Whether the CIP had to be on the prime's template (yes). Whether Level 3 services could be priced as a separate line (yes). And whether the twelve months ran from award or from contract start (award).

## Step 3: what Aces High wrote

The gateway answer was one page. The product security answer was two. Here's the substance, with where each piece came from.

| What it said | Where it came from |
|---|---|
| "We hold DCC Level 2, certificate number and expiry attached, covering all business-critical operations of the legal entity bidding. Scope diagram attached." | [Example B](24-example-b-standalone-certification.md), [Chapter 7](07-scoping.md) |
| "CIP to Level 3: one partially met control (patch management on one isolated CNC machine) and six Level 3 controls. Milestones dated from award, certificate by month 12. Level 3 services priced as a separate line." | [Chapter 10](10-the-last-mile-to-level-3.md), [Chapter 16](16-choosing-the-level.md) |
| "Encryption in transit for all systems and at rest for all except one isolated machine, which has a documented exception and compensating controls. Monitoring by a named managed detection and response service." | [Chapter 13](13-the-hierarchy-of-requirements.md), replacing the 2022 library paragraph |
| "Leavers' accounts are disabled on their last working day. Measured monthly from HR and directory audit logs; every leaver since the process changed was disabled on the day." | [Chapter 15](15-measurable-not-bland.md) |
| "DEFCON 658 and the SAL flow down to our CAM programmer and inspection bureau. The inspection bureau holds Level 2." | [Chapter 11](11-flowing-down-to-subcontractors.md) |
| The five firmware requirements, each with a metric, an owner and current evidence: signing key on a hardware token with two-person release, verified at boot; no default credentials, checked in the release test; SBOM generated by the build and shipped with every release; a published vulnerability reporting address with a two-working-day acknowledgement; fielded-unit patches within a stated time for critical issues | [Chapter 18](18-two-strands.md), [Chapter 20](20-why-we-follow-800-53-says-nothing.md) |
| Each firmware requirement mapped to the 05-138 controls it extends and to the 800-53 controls Prime A's engineer recognised, including SI-7, CM-14 and IA-5 | [Chapter 19](19-one-framework-of-record.md), [Chapter 20](20-why-we-follow-800-53-says-nothing.md) |
| Owain named as product security owner, Rhys as deputy, Bethan accountable | [Chapter 18](18-two-strands.md) |

Before submission, Gethin ran the handover in advance. Every sentence was read by the person who would own it if Aces High won, and each said yes or had the sentence changed ([Chapter 17](17-the-handover.md)). Two sentences changed. One was Owain's patching time for fielded units, which he halved from a promise he'd been sure of to one he could keep with a sensor housing in a field in the rain.

## Step 4: how it was scored

The rival this time was a larger firm from the Midlands that already held Level 3.

| | Aces High | Rival |
|---|---|---|
| Cyber gateway | Pass (Level 2 + CIP) | Pass (Level 3) |
| Product security (0 to 5) | 5 | 2 |
| Product security, weighted (9 of 60 quality points) | 9.0 | 3.6 |
| Other seven quality questions (of 51) | 41.6 | 43.0 |
| Quality total (of 60) | 50.6 | 46.6 |
| Price | 4% higher | Lowest |
| Price score (of 40) | 38.5 | 40.0 |
| Total (of 100) | 89.1 | 86.6 |

Figures are notional. The price score uses the "lowest price divided by your price" formula, as in Example A.

The rival was better on the other seven questions and cheaper. Take the product security question away and the rival wins, 83.0 to 80.1. The debrief said its firmware answer "stated compliance with NIST SP 800-53 and referenced a Secure by Design approach, but did not address the five requirements in the clarification schedule with specific, measurable commitments".

## Step 5: the handover, for real

The award letter arrived on a Tuesday. On the Thursday, Bethan held the handover meeting again, this time from the signed contract, not the submitted response ([Chapter 17](17-the-handover.md)). Fourteen new commitments joined the register, taking it to 43. The CIP became a contractual clock, starting on the date of the letter. The Level 3 services were ordered that afternoon.

What happened next is [Example C](25-example-c-level-2-to-level-3.md).

## The finding nobody expected

Aces High expected the certificate to matter, and it didn't. The rival held the level Aces High was only promising, and the gateway scored them identically. Every point of difference was in a question DCC doesn't assess.

The real surprise was the clarification. Gethin's phone call turned "comply with 800-53" into five plain requirements, and Prime A shared them with every bidder, as it should. So everyone had the same five requirements, a week before the deadline. But only one bidder had spent the previous month building the answers to them, because only one bidder had asked the question. The rival read the schedule, and answered it with the sentence it had always used.

A clarification question looks like a request for help. It's also a head start. Asking it means you understand the concern before anyone else knows there was one.

## Example A against Example E

| | Example A, lost | Example E, won |
|---|---|---|
| Price | Cheapest | 4% dearer |
| Certificate | None | Level 2 + dated CIP |
| Security words | 487, all bland | Three pages, every sentence owned |
| Marking scheme | Read at the debrief | Read in the first hour |
| Clarifications | None | Four, one by phone |
| Product security | Not asked, not considered | The deciding question |
| After award | Nothing to hand over | Register, owners, a twelve-month clock |
| Security score | 1 of 5 | Gateway pass, then 5 of 5 |

Same firm. Same factory. Same Dai, still running Windows XP when the second bid went in. What changed wasn't the controls so much as the ability to show them, and to say exactly what would be done, by whom, with nothing borrowed.

## What it hands on

A won contract, a twelve-month CIP, 43 owned commitments and a firmware signing key that two people have to agree to use. The year that follows is [Example C](25-example-c-level-2-to-level-3.md). The lunch after that is [Example D](26-example-d-after-the-takeover.md).

## Good enough check

- Did you read the marking scheme before writing anything?
- Did you find out what the buyer actually wants, by asking, before the deadline?
- Is every security sentence specific, measured, owned and true on the day you submit it?
- Does the bid answer the product security question as well as the organisational one?
- Did every owner agree to their sentence before it went in?
- On award, did the commitments go into a register the same week?

If yes, your security answer is doing what Example A's couldn't: winning points, not just avoiding them.

Right then. Put the kettle on. It boils offline now.
