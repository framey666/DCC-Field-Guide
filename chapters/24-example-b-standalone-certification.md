> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Worked example B: Standalone certification, or ten months, one machine and a label on a switch

> **Notional example.** Aces High Precision, its certification body and its CNC machine are fictional. Dai has been shown this chapter and has not rebooted.

Parts 1 and 2 followed Aces High one chapter at a time, each corner showing one step. This example puts the whole first certification in one place: what happened in what order, what it cost, what was decided and why, and what the team would do differently. It aims for Level 3 and lands on Level 2.

It draws on [Chapters 2](02-translating-mod-language.md) to [9](09-assessment-day.md). If you've read those corners, the events will be familiar. The numbers and the decision log are new.

## The situation, in one paragraph

Aces High Precision: about 80 staff in one unit in Wales, plus a shipping container. Google Workspace, an AWS-hosted drawing portal for customers, a factory network of CNC machines, one of which, Dai, runs Windows XP and hasn't been rebooted since 2014. Six defence contracts across three primes and the MOD. It has just lost a bid on its security answer ([Example A](23-example-a-the-lost-bid.md)). It holds Cyber Essentials Plus for "head office and cloud" and ISO/IEC 27001 for the drawing portal. It has never been independently assessed against Def Stan 05-138.

## Step 1: the timeline

| Month | What happened | Chapter |
|---|---|---|
| 0 | Debrief on the lost bid. Board agrees to pursue DCC | [A](23-example-a-the-lost-bid.md) |
| 1 | Level register built: floor Level 2 from the Mk 2 Pony; Level 3 in the Mk 3 pipeline. Aim set at Level 3 | [3](03-how-the-level-is-set.md) |
| 1 | SAL read properly: Dai's CNC programs are OFFICIAL-SENSITIVE, loaded by USB from the canteen-menu PC | [2](02-translating-mod-language.md) |
| 2 | Gap register against Level 3: 31 no gap, 62 scope gaps, 51 control gaps. Factory "segmentation" found to be a label | [4](04-def-stan-05-138-issue-4.md), [5](05-issue-3-to-issue-4.md) |
| 3 | CB two chosen over the CE+ provider. Evidence drive set to locked retention | [6](06-who-assesses-you.md) |
| 3 to 4 | Scoping with the five lenses. NAS, CMM PC, payroll bureau account, container server and out-of-hours IT provider found | [7](07-scoping.md) |
| 4 | Remote-support tool removed from the PC that loads Dai. Container server switched off. Payroll shared account replaced | [7](07-scoping.md) |
| 4 | Managed detection and response service started | [9](09-assessment-day.md), [10](10-the-last-mile-to-level-3.md) |
| 4 to 6 | Dai segmented, one-way transfer station installed. CE+ re-scoped to include the factory | [5](05-issue-3-to-issue-4.md), [9](09-assessment-day.md) |
| 5 to 7 | Nineteen policies rescoped. Device management extended from 64 to 91 devices | [8](08-building-the-evidence-pack.md) |
| 7 to 8 | Evidence index completed, one row per question. Dry runs with each owner | [8](08-building-the-evidence-pack.md) |
| 9 | Submission. Two clarification rounds | [9](09-assessment-day.md) |
| 10 | Practical: one remote day, one site day. Dai's patch management scored partially met. Certified at Level 2 | [9](09-assessment-day.md) |

## Step 2: the decision log

Seven decisions shaped the result. Each is recorded with the reason, because the next person will want to know.

| Decision | Options considered | Chosen | Why |
|---|---|---|---|
| Target level | Level 2 (the floor) or Level 3 (the pipeline) | Hybrid Level 2 and 3 | The Mk 3 bid needs Level 3. A hybrid lands on Level 2 if Level 3 isn't met but the Level 2 bar is, and the team was confident of Level 2, so the downside is small |
| Certification body | CE+ provider, a stranger, or the firm that ran the portal pen test | CB two, the stranger | The CE+ provider had advised excluding the factory. Scope was the biggest question; Bethan wanted fresh eyes |
| Factory network | Exclude as OT, or include | Include | It makes every part Aces High sells. "If it can stop the business, it's in" |
| Dai | Replace, retrofit, retire the line, or segment and document | Segment and document, for now | Replacement was £180,000 and eight months. The assessment was in six |
| Out-of-hours IT provider | Keep as is, replace, or bring under supplier controls | Supplier controls: access review, new clause, current CE | Cheaper than replacing, and the provider was otherwise competent |
| Monitoring | Build in-house, buy a managed service, or defer | Managed service, from month 4 | Needed for Level 3; six months of running would be evidence in itself |
| Evidence store | Existing shared drive or a new one | New drive, retention locked | The old one would have deleted the evidence after 24 months |

## Step 3: what it cost

| Item | One-off | Annual | Notes |
|---|---|---|---|
| Certification body, hybrid Level 2 and 3 assessment | £9,500 | Annual attestation, small | Notional. Ask several CBs |
| Dai segmentation and one-way transfer station | £7,800 | £600 | Firewall, transfer appliance, cabling |
| Device management licences for 27 more devices | £0 | £1,600 | |
| Managed detection and response | £2,000 setup | £26,000 | Same figure as [Chapter 10](10-the-last-mile-to-level-3.md) |
| CE+ re-test with the factory in scope | £1,800 | Part of annual renewal | |
| Retention-locked evidence drive | £0 | £0 | A setting, not a purchase |
| Removing the remote-support tool | £0 | £0 | Twenty minutes |
| External total | £21,100 | £28,200 | |

All figures notional and illustrative.

And the cost nobody budgets for: people's time. Bethan kept a rough log.

| Activity | Internal days | Share |
|---|---|---|
| Finding out what Aces High actually had: inventory, scoping, data flows | 52 | 41% |
| Evidence: rescoping policies, collecting records, building the index | 29 | 23% |
| New or changed technical controls | 23 | 18% |
| Assessment: submission, clarifications, practical, dry runs | 23 | 18% |
| Total | 127 | |

That's about six months of one person's working time, spread across Bethan, Rhys, the production manager, HR and finance. (Notional.)

## Step 4: the result

Every objective scored above 80% and no control scored zero, so Level 2 was met comfortably. At Level 3 every control must be fully met, and one wasn't: patch management, because Dai can't be patched. Segmentation, one-way transfer and scanning reduced the exposure, and the assessor said the risk was well managed. But the control asks for vulnerabilities to be remediated, and Dai's weren't. Partially met. Certified at Level 2. ([Chapter 9](09-assessment-day.md) tells the assessment day itself.)

Everything else in the Level 3 set, including continuous monitoring, scored fully met.

## The finding nobody expected

Two things, both visible only when the whole project is laid out.

The first is in the effort table. The largest share of the work, 41%, went on finding out what Aces High had. Not on new controls, which took 18%. The firm didn't lack security so much as it lacked a picture of itself. Most of the controls existed; they just stopped at the edge of the portal or the office door.

The second is in the cost table. The single change that removed the most risk, taking the remote-support tool off the PC that loads Dai, cost nothing and took twenty minutes. The most expensive item, monitoring, was mainly there for Level 3. And the item that cost Aces High Level 3, Dai, was known to be a problem from month 4. The team chose the hybrid anyway, knowing it would probably land on Level 2, because the hybrid cost little more and produced an exact list of what Level 3 still needed.

Landing on Level 2 wasn't a failure. It was the plan working, one control short.

## What they'd do differently

| Next time | Because |
|---|---|
| Start the device inventory before anything else | It drove scope, evidence and half the surprises |
| Start "do it" evidence collection in month 1 | Several controls had only one cycle of records by submission |
| Decide Dai's long-term future at the start, not the end | The Level 3 gap was always going to be Dai |
| Book every owner's diary for the practical when booking the CB | One owner nearly missed the site day |
| Read every certificate's scope statement in week one | CE+ and ISO scopes hid the factory for years |

## What it hands on

The Level 2 assessment report, with one partial and four "monitor" comments, becomes the starting point for [Example C](25-example-c-level-2-to-level-3.md). The board's question is no longer whether Aces High can get to Level 3, but what it costs to stay there and whether the Mk 3 pays for it ([Chapter 16](16-choosing-the-level.md)).

## Good enough check

- Is there a timeline with the scope work at the front, not the back?
- Is every major decision logged with its reason?
- Do you know both the external cost and the internal days?
- If you chose a hybrid assessment, did you know in advance which control was most likely to stop Level 3?
- Does your Level 2 report become a work plan, not a framed certificate?
