> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Worked example C: Level 2 to Level 3, or the year Dai got a new brain and the kettle got a ticket

> **Notional example.** Aces High Precision, its prime, its telecoms and its CNC machine are fictional. No digger was harmed in the making of this chapter, though one was spoken to quite firmly.

[Example B](24-example-b-standalone-certification.md) ended with Aces High at Level 2, one control short of Level 3. [Chapter 10](10-the-last-mile-to-level-3.md) costed the gap and [Chapter 16](16-choosing-the-level.md) decided who should pay for it. This example is the year in between: the Mk 3 Pony is awarded on Level 2 plus a twelve-month Cyber Improvement Plan (CIP), and Aces High has to turn a plan into a Level 3 certificate before the clock runs out.

How the bid was won is [Example E](27-example-e-the-winning-bid.md). This one starts the morning after.

## The situation, in one paragraph

Aces High holds Level 2 across the whole legal entity, with one partially met control (patch management, because Dai can't be patched) and four "monitor" comments. Managed detection and response (MDR) has run for over a year. Prime A has awarded the Mk 3 Mechanical Pony subcontract with a contractual CIP: Level 3 within twelve months of award, progress reported quarterly. The board has approved Dai's retrofit (£38,000) and the Level 3-only services, which were priced into the bid and contracted on award. Bethan owns the plan. Rhys does most of it.

## What the rules say

| Source | What it says | Status |
|---|---|---|
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) v2.2 | Level 3 is reached only through a combined Level 2 and 3 assessment of 145 controls. Every control must be fully met; if you fall short, you get Level 2 only if you've met the Level 2 bar | Established |
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), Table 1 | Level 3 adds 1204, 2209, 2415, 2425, 3102 and 4202, with 3102 replacing 3101 | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf) | Certify at the highest level required across your contracts, for the legal entity | Established |
| [CSM guidance](https://www.gov.uk/guidance/cyber-security-model), December 2026 | A CIP is at the buying organisation's discretion | Established |
| This example | A reassessment to Level 3 is a fresh combined assessment, so a new three-year certificate replaces the Level 2 one | Assumption: confirm the dates and the treatment of your current certificate with your CB |

The first row is the one that shapes the year. There's no "Level 3 top-up" that tests only the gap. Aces High will be assessed on all 145 controls again, which means the Level 2 controls have to stay true while everyone's attention is on the new ones.

## Step 1: the CIP plan

Bethan works backwards from month 12. The CB needs the submission about two months before a certificate, and she wants a month of slack. So everything has to be operating, with records, by month 8.

| Month | Planned | Actually happened |
|---|---|---|
| 0 | Award. Contract the Level 3-only services. Book the CB for month 9 | As planned. CB booked the same week |
| 1 to 2 | Discovery, integrity monitoring and service account tooling installed | Discovery found more than expected (Step 3) |
| 2 to 3 | Dai retrofit: three-week line stop | Five weeks. Program conversion overran (Step 2) |
| 3 | Second internet line installed. Redundancy assessment written (4202) | As planned, or so everyone thought |
| 3 to 8 | Records accumulate: alerts, tickets, patch cycles, intelligence actions | As planned |
| 6 | First Dai patch cycle | As planned |
| 7 | Dry run with each owner | Interrupted by a digger (Step 4) |
| 8 | Submission | Week 3 of month 8 |
| 9 | Practical | As planned |
| 10 to 11 | Certificate | Month 11. CIP closed with a month to spare |

Prime A's quarterly CIP report used the same table, with the right-hand column filled in honestly. (Author's view: a prime that sees an overrun reported in month 3 relaxes. A prime that finds it in month 11 does not.)

## Step 2: Dai

The retrofit replaced Dai's controller and its Windows XP front end with a supported controller. The machine itself, the frame, spindle and axes bought in 2009, stayed. Three things happened that the costing hadn't covered.

The first was program conversion. Every fetlock program had to be converted to the new controller's dialect and proved on scrap titanium. The quote assumed three weeks. Ffion, the freelance CAM programmer, found that a third of the programs had been hand-edited at the old controller over the years, and nobody had written the edits down. Proving them took five weeks and £3,400 more of Ffion's time. The fetlock line ran on stock for the last fortnight, and Prime A was told before it noticed.

The second was the controller's update route. Out of the box, the new controller wanted to connect to its maker's cloud service for licences and updates. That would have put a path from the internet to the machine that makes OFFICIAL-SENSITIVE parts, through the segment Example B spent months building. Rhys asked the maker for offline update packages. They exist, are signed, and arrive quarterly. They now cross into the factory segment through the same one-way transfer station as the CNC programs, with the signature checked on the way. The cloud connection is disabled, and the configuration is recorded.

The third was the old front-end PC. It was switched off and labelled "do not use" on the day of the retrofit. Discovery found it three weeks later, switched back on by a night-shift operator who needed somewhere to read the shift handover sheet. It was removed from the building. The operator got a tablet.

By the practical, Dai had two patch cycles on record: month 6 and month 9. Patch management scored fully met.

## Step 3: the six controls

| Control | What Aces High did | What happened | Evidence at the practical |
|---|---|---|---|
| 1204 Threat intelligence | Added to the MDR service | Month 4: a bulletin on a CNC controller vulnerability family led Rhys to check the new controller's firmware version and confirm it was patched. Recorded as an action | Intelligence reports, the action log, the firmware check |
| 2209 Automated service accounts | Tooling for Workspace and AWS service accounts | Found 23 service accounts. Owners for 14. One, a backup account with a password set in 2016, belonged to the out-of-hours IT provider, who'd forgotten it existed. Rotated and brought under the tool | Configuration, the clean-up record, an automated rotation working |
| 2415 Automated detection of unauthorised components | Network discovery across office and factory | 31 unknown devices in week one. 29 were explicable. The other two were the old Dai front end (Step 2) and a Wi-Fi kettle in the quality lab. Each went through change management | Tool output and the tickets that followed |
| 2425 Integrity verification | Hashing of CNC programs on the quality-lab NAS, plus portal and controller firmware | 140 alerts in the first week: the CAM software rewrote a timestamp in each file's header whenever Ffion opened it. Each alert raised an incident ticket, as the control requires. Rhys changed the check to hash the program body, not the header | Monitoring scope, tuning record, alerts and incidents since tuning |
| 3102 Continuous monitoring | Already running; coverage extended to the new controller and the second line | The "new" comment from Example B was answered with more than a year of factory-segment alerts | Coverage review, test alerts, investigated alerts |
| 4202 Redundant networking and telecoms | Assessment written; second line from a second provider | See Step 4 | The assessment, the revised assessment, the incident record |

The kettle's ticket reads, in full: "Unauthorised IoT device on factory segment. Owner: quality lab. Business justification: tea. Action: removed from network. Kettle now boils offline." It was the most-read document in the evidence pack, and the assessor asked for a copy.

## Step 4: the digger

In month 7, a contractor resurfacing the industrial estate's access road cut a duct. Both internet lines went down for nine hours.

The redundancy assessment written in month 3 said Aces High had two lines from two providers. True. It didn't say that both providers ran their cables through the same duct, to the same pole at the estate entrance. Nobody had asked. Two providers isn't the same as two routes.

The outage did what a dry run couldn't. The MDR service raised the loss of telemetry within minutes. The incident process ran. The portal, being in AWS, stayed up; the office and factory couldn't reach it. Rhys reopened the 4202 assessment, added path diversity as a criterion, and bought a mobile-data failover router: £900 and £360 a year. It was tested, and the test recorded, in month 8.

At the practical, the assessor spent longer on this than on anything else, and seemed pleased. The control asks you to assess redundancy and implement it where needed. Aces High had an assessment, a real event that proved it wrong, a revised assessment and a tested fix. That's a control operating, not a control documented.

## Step 5: the cost

| Item | Budget one-off | Actual one-off | Budget annual | Actual annual |
|---|---|---|---|---|
| MDR, already running | None | None | £26,000 | £26,000 |
| Threat intelligence | None | None | £4,000 | £4,000 |
| Discovery and integrity monitoring (2415, 2425) | £6,000 | £6,000 | £7,000 | £7,000 |
| Service account tooling (2209) | £3,000 | £4,200 | £1,500 | £1,500 |
| Second internet line (4202) | £1,200 | £1,200 | £3,600 | £3,600 |
| Mobile-data failover (4202, revised) | None | £900 | None | £360 |
| Dai retrofit | £38,000 | £41,400 | £2,500 | £2,500 |
| Total | £48,200 | £53,700 | £44,600 | £44,960 |

Service account tooling needed two days of a consultant's time to configure for both Workspace and AWS. The combined assessment fee was £9,500, which [Chapter 16](16-choosing-the-level.md) had averaged at about £3,000 a year. (All figures notional.)

The overrun was £5,500 one-off, 11%, and £360 a year. Most of it was Dai, as everyone had privately expected.

## Step 6: the reassessment

The combined assessment covered all 145 controls. Every control was fully met. Certified at Level 3, in month 11.

The assessor left three comments. Two were documentation. The third noted that the 2425 tuning record was "the most honest thing in the pack". Bethan has had it framed. Rhys pretends not to have noticed.

Under ISN 2026/01, Aces High now holds Level 3 for the whole legal entity for as long as the Mk 3 runs. Prime B's drone-mount work needs Level 1. It gets Level 3 anyway, which [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf) says is fine.

## The finding nobody expected

Everyone expected Dai to be the risk to Level 3, because Dai had been the risk to Level 3 for two years. Dai came in five weeks late and 9% over, and was fully met.

The control that nearly cost Level 3 the second time was one nobody had worried about: a second internet line, a £1,200 job, assessed in an afternoon. If the digger had come in month 10 instead of month 7, the 4202 assessment would have gone to the practical still saying "two providers", and the assessor would have asked the question nobody else had. At Level 3, a partially met control isn't a comment. It's Level 2. Example B's cliff edge was a machine everyone knew about. Example C's was a duct nobody had looked at.

The second surprise was smaller. The new controls found more than they cost. Discovery, service account tooling and integrity monitoring were bought to satisfy Level 3, and in their first month they found a live XP machine, a forgotten privileged account and a kettle. None of those were Level 3 problems. They were Level 2 problems that Level 2 hadn't been designed to find.

## What they'd do differently

| Next time | Because |
|---|---|
| Ask "same route?" for every redundancy, not "same provider?" | Two providers in one duct is one line with two invoices |
| Inventory hand-edits at the machine before quoting a retrofit | A third of Dai's programs weren't what the files said |
| Check every new device's default update route before it's installed | The fix for Dai nearly reopened the hole the segment had closed |
| Run the new detection tools for a month before writing the plan | They found work the plan didn't contain |
| Plan to be reassessed on everything | The combined assessment tests all 145 controls, not the gap |

## What it hands on

Aces High holds Level 3, with an annual running cost of about £45,000 paid for by the Mk 3 (Chapter 16's arithmetic), and three years until the next full assessment. It also holds the habit of reporting honestly to its prime. Six months after the certificate, the managing director has lunch with a rail-and-confectionery group that would like to buy the company. What happens to Level 3 when someone else's HR, payroll, finance and service desk arrive is [Example D](26-example-d-after-the-takeover.md).

## Good enough check

- Did you plan for a full combined assessment, not a gap check?
- Is every Level 3 control producing records months before submission, not weeks?
- Did you check what each fix for one control does to the others?
- Does every redundancy claim survive the question "what single thing takes both out?"
- Is your CIP progress reported with the overruns in it?
- When the new tools find old problems, do the old problems go through change management like everything else?
