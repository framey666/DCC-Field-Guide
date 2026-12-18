> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Worked example A: The lost bid, or cheaper, and still second

> **Notional example.** Aces High Precision, its rival, its prime and the scoresheet are fictional. The slide is fictional too, though you've probably seen it.

This is the bid that started it. Before Aces High scoped anything, assessed anything or met an assessor, it lost a contract it expected to win. It was the cheapest bidder. It lost on the security answer.

The example walks through what was written, how it was scored and what the debrief showed. It draws on Part 3 ([Chapters 13](13-the-hierarchy-of-requirements.md) to [17](17-the-handover.md)), and it's written for bid managers as much as security leads.

## The situation, in one paragraph

Aces High Precision is a Welsh engineering firm of about 80 people, machining titanium fetlock joints for the Army's Mk 2 Mechanical Pony through Prime A. In the spring before it started on DCC, Prime A tendered a new work package: saddle-frame mounting brackets for the same vehicle, five years, OFFICIAL-SENSITIVE drawings. The ITT required Def Stan 05-138 issue 4 at Level 2, evidenced by a DCC certificate or a Cyber Improvement Plan. Aces High had neither yet. It had machined parts for Prime A for nine years and assumed that counted.

## Step 1: what the ITT asked

The security question was one of eight quality questions. The marking scheme was published with the ITT.

| Item | Detail |
|---|---|
| Question | "Describe how you will meet the cyber security requirements of this contract, including Def Stan 05-138 at the level specified, and how you will protect the Authority's information." |
| Word limit | 500 |
| Weight | 10% of the quality score |
| Quality share | 60% of the total, price 40% |
| Scoring | 0 to 5. A 4 or 5 needed "specific, evidenced commitments with named controls and clear ownership" |

The marking scheme said, in plain words, what scored. Nobody at Aces High read that line until the debrief.

## Step 2: what Aces High wrote

The answer was assembled on the last afternoon from the answer library and a slide deck. Here's the substance, paraphrased.

| What it said | What it was really saying |
|---|---|
| A slide titled "Our Secure by Design approach", with a padlock, a shield and a circular arrow | Secure by Design is the MOD's approach to capability assurance. It isn't something a supplier "has" ([Chapter 18](18-two-strands.md)) |
| "Our IT team of three qualified professionals..." | Headcount, not controls |
| "Appropriate monitoring is in place across our estate" | Nothing measurable ([Chapter 15](15-measurable-not-bland.md)) |
| "We will achieve compliance with all applicable standards" | No level, no date, no plan |
| "We have worked with Prime A for nine years without incident" | True, but not evidence of anything a 05-138 control asks |
| 487 words | Close to the limit, and every one of them bland |

There was no DCC level, no scope, no CIP and no named control. The word "Level" didn't appear.

## Step 3: what the rival wrote

The winning bidder, a firm about the same size from the other side of the Severn, wrote 180 words. Again paraphrased.

| What it said | Why it scored |
|---|---|
| "We hold DCC Level 2, certificate number and expiry attached, covering all business-critical operations of the legal entity bidding." | The required level, evidenced ([Chapter 14](14-issue-3-versus-issue-4-in-a-bid.md)) |
| "Scope includes our design office, machine shop and cloud services. Diagram attached." | Showed scope, the hard part ([Chapter 7](07-scoping.md)) |
| "Authority drawings are held only in our managed drawing system, access by role, reviewed quarterly by the contract manager." | Specific, measurable, owned |
| "DEFCON 658 and the SAL will be flowed down to our one subcontractor, which holds Level 1." | Supply chain answered ([Chapter 11](11-flowing-down-to-subcontractors.md)) |
| "Our security lead is the named point of contact for incidents." | Ownership |

The rival had certified early, in the first months of the scheme. Its answer was short because the certificate did most of the work.

## Step 4: how it was scored

| | Aces High | Rival |
|---|---|---|
| Security question (0 to 5) | 1 | 4 |
| Security, weighted (6 of 60 quality points) | 1.2 | 4.8 |
| Other seven quality questions | 42.0 | 42.0 |
| Quality total (of 60) | 43.2 | 46.8 |
| Price | Lowest | 3% higher |
| Price score (of 40) | 40.0 | 38.8 |
| Total (of 100) | 83.2 | 85.6 |

Figures are notional. The price score uses the common "lowest price divided by your price" formula.

Aces High lost by 2.4 points. The security answer alone cost it 3.6.

## Step 5: the debrief

Bethan, the operations manager, asked for a debrief. Prime A's buyer was candid. The evaluators had found Aces High's answer "generic". The slide was "not relevant to the question". There was "no evidence of the required certification or a plan to obtain it". One evaluator had written in the margin: "Could be any company."

Then the buyer said the thing Bethan remembered. "Your price was better. If you'd just told us what level you'd get to and by when, you'd probably have won."

Each point on the security question was worth 1.2 weighted points. A Cyber Improvement Plan with a date and a named scope would likely have scored a 3: two points more, 2.4 weighted, exactly the gap. A 4 would have won outright. (Notional arithmetic. Under the 2026 allowance, buyers were asked to be realistic about remediation timescales; see [Chapter 14](14-issue-3-versus-issue-4-in-a-bid.md).)

## The finding nobody expected

Everyone at Aces High assumed it had lost on price, because that's what you assume when you lose. It hadn't. It was the cheapest bidder by 3%. It lost on quality, specifically on 487 words that said nothing, against 180 words that said exactly what was asked.

And the longer answer had taken more effort to write. The rival's short answer was cheap to produce because the hard work, certification, had already been done.

## What it hands on

| Lesson | Chapter | What Aces High did next |
|---|---|---|
| The level is set by the contract, and the bid must name it | [3](03-how-the-level-is-set.md), [14](14-issue-3-versus-issue-4-in-a-bid.md) | Built a level register across all six contracts |
| Certification is a programme that finishes before the bid | [14](14-issue-3-versus-issue-4-in-a-bid.md), [16](16-choosing-the-level.md) | Started DCC: [Example B](24-example-b-standalone-certification.md) |
| A dated CIP beats silence | [14](14-issue-3-versus-issue-4-in-a-bid.md) | CIP template kept ready for every bid |
| Bland words score zero | [15](15-measurable-not-bland.md) | Rebuilt the answer library around control, metric, owner |
| Secure by Design isn't a supplier badge | [18](18-two-strands.md) | Retired the slide |

## Good enough check

- Did the answer name the required level, and either a certificate or a dated CIP?
- Did it show scope?
- Did every claim name a control, a metric or an owner?
- Did someone read the marking scheme's top-band wording before writing?
- After a loss, did you ask for a debrief and check whether it was really price?

The slide, for the record, is now in a folder called "Archive (do not use)". Gethin, who joined as bid manager a few months later, found it twice before it stopped turning up in drafts.
