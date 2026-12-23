> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 10: The last mile to Level 3, or the wall, the cliff edge and the bill

You have a Level 2 certificate. It came out of a hybrid Level 2 and 3 assessment, and the report says you met the Level 3 bar on everything except one control. One. Somebody in the boardroom says "so we're 99 per cent of the way to Level 3", and everyone nods.

It's a natural reading and it's wrong in two directions. Wrong because Level 3 is pass or fail on every control, so 99 per cent is a fail. And wrong because the step from Level 2 to Level 3 isn't really about that one control. It's about whether you can run the whole 144 at full marks, all the time, and pay for the things that let you prove it.

This chapter is the author's argument about where the hard parts are, built on the counts in the standard and the scoring rules in IASME's guidance. The line, which is a view rather than a fact:

> **Level 2 is the wall: breadth. Level 3 is the cliff edge: one partial control and you fall back to Level 2, then pay someone to watch at 3 a.m. to stay there.**

The rest of the chapter explains each clause, and where the evidence supports it and where it doesn't.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), Table 1 | Level 1 to Level 2 adds 41 controls (including 0002, Cyber Essentials Plus) and drops 2300, 2502 and 2504 for stronger versions: 101 to 139. Level 2 to Level 3 adds 1204, 2209, 2415, 2425, 3102 and 4202 and drops 3101, which 3102 supersedes: 139 to 144 | Established (counted 2026-12-18) |
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) (v2.2), "DCC Scoring Guide" | Levels 1 and 2 pass at 80 per cent of points per objective with no control at 0. Level 3 passes only if every control is fully met. Level 3 is reached only by a hybrid Level 2 and 3 assessment of 145 controls, which awards Level 2 if only the Level 2 bar is met | Established |
| Same, control 3102 | 3102 needs 24x7x365 security event monitoring and correlation of identified production and non-production systems. It "does not necessarily require a 24/7/365 staffed Security Operations Centre": for some applicants, automatic alerting and quarantine with next-working-day or on-call investigation may be enough | Established |
| [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) | Same assessment method and sampling at every level. You can't move up a level by assessing only the added controls | Established |
| IASME pass rates by level | Not published at the time of writing | Checked 2026-12-18. The argument below doesn't rely on them |

## Think of it like this

Climbing a hill. The first long slope is a slog: wide, steep, lots of ground to cover. That's Level 2. Most of the effort of the whole day is there, and plenty of people stop at the top of it, which is a perfectly good place to be.

Then there's a ridge to the summit. It's short. It's not much higher. But it's narrow, and one bad step puts you back down on the slope. And once you're on the summit, someone has to keep a light on up there, every night, for as long as you want to say you're on top.

## The wall: Level 2 is breadth

Level 1 to Level 2 is 41 new controls and three stronger replacements. [Chapter 4](04-def-stan-05-138-issue-4.md) sets out their themes: board direction, independent assurance, automation, multi-factor authentication as a control in its own right, privileged access, data protection, tested recovery, culture and training, a real monitoring and triage capability, exercised incident response, and business continuity risk.

That's the wall. It's wide rather than deep. Very few of those controls are exotic, but almost every part of the organisation has to change something, and each change needs evidence that it's operating over time. For most suppliers coming from issue 3, this is where the months go. (Author's view. Without pass rates, the claim rests on the control counts and on the breadth of the scope changes in [Chapter 5](05-issue-3-to-issue-4.md).)

## The cliff edge: Level 3 is zero tolerance

Here is the part the boardroom misses. At Level 2, a control scored partially met is survivable, as long as its objective still reaches 80 per cent and nothing scores zero. At Level 3, every one of 144 controls must be fully met. There is no 80 per cent.

That changes what the gap from Level 2 to Level 3 actually is.

| What people think the gap is | What the gap actually is |
|---|---|
| Five more controls (net) | Five more controls, plus every control you scored partial at Level 2 |
| A project to add capabilities | A project to remove every partial, everywhere in scope, and keep them removed |
| Measured by the controls Level 3 adds | Measured by your weakest control anywhere in the 144 |

So the first job on the last mile isn't buying anything. It's reading your Level 2 assessment report and listing every partial. Each one is a Level 3 fail waiting to happen. Some will be documentation, some will be scope edge cases, and some, like an unpatchable machine on a production line, will be genuinely hard.

Two caveats, both honest. First, assessors can use judgement to add or remove a point (Applicant Guide, "Assessor Judgement"), and ISN 2026/01 lets Certification Bodies agree a proportionate interpretation of controls that don't fit your operations. The guide's own example is a control where you can show three requirements out of five, and the assessor decides it's effectively met and marks it fully met. That's judgement about whether the control is met, not a tolerance for partials: the Level 3 pass mark is still every control, fully met. The guide doesn't say whether the same judgement could stretch to a well-mitigated legacy partial, so put that to your CB early. Second, the cliff edge has a safety net, with a condition. Because Level 3 is only assessed as a hybrid, falling off it lands you on Level 2, provided you've met the Level 2 bar. Miss that as well and you've failed both.

## The bill: Level 3 is a running cost

The six controls Level 3 adds are few, and most of them are things you operate rather than build.

| Control | What it asks (paraphrased) | Why it bites | Evidence that closes it |
|---|---|---|---|
| 1204 | Threat intelligence, internal or external, feeding risk assessment, architecture, monitoring, hunting and response | It has to inform decisions, not just arrive in an inbox | Who receives and analyses intelligence (team, shared function or managed service), and records of action taken |
| 2209 | Automated management of system and service accounts | Small firms rarely have tooling for non-human accounts | The mechanism's configuration, an example of it working, and how it's managed |
| 2415 | Automated detection of misconfigured or unauthorised components, handled through vulnerability, incident and change processes | Needs continuous discovery, not an annual inventory | Tool output and the tickets that followed detections |
| 2425 | Integrity verification of web-facing and critical software and firmware, triggering incident response on a discrepancy | Must cover the things you can least afford to have changed | Scope of monitoring, alerts, and the incident records they triggered |
| 3102 (replacing 3101) | 24x7x365 monitoring and correlation of identified production and non-production systems | Someone, or something, has to be watching at three in the morning on Boxing Day | Monitoring policy and scope, coverage reviews, test alerts, and evidence alerts are investigated |
| 4202 | Assess, and where needed implement, redundant networking and telecoms | The answer may be "yes, we need a second line", which is a monthly bill | The assessment, and the redundancy if the assessment says so |

Sources: [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), Table 1; [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf), Expected Evidence for each control. Paraphrases are the author's.

3102 is the big one, and it's worth being precise about who watches at 3 a.m. It doesn't have to be you, and it doesn't have to be a SOC. The control text needs 24x7x365 monitoring and correlation. IASME's guidance says that doesn't necessarily mean a staffed 24x7 Security Operations Centre: automatic alerting and quarantine, with an on-call analyst or next-working-day investigation, may be proportionate for some applicants. So the established requirement is continuous detection and response. In practice, for most suppliers, that means outsourced managed detection and response (MDR), not an in-house SOC, and its subscription is the single biggest line in the Level 3 running cost. (Assumption: the usual route for small and medium suppliers. A firm with automated quarantine and a willing on-call rota may get there without one.)

Add up the six and a pattern appears. Threat intelligence, automated discovery, integrity monitoring and 24x7 detection are mostly subscriptions or services. Redundant telecoms is a monthly bill. Only 2209 looks like a one-off project, and even that needs someone to watch it. The cost of Level 3 is mostly the cost of operating it, every year, for as long as you hold the certificate. (Assumption, by inspection of the controls. Your mix of build and buy will vary.)

> **Myth: "Level 3 is only five more controls than Level 2."** Five more controls, yes. But each of them is mostly a service you run, and the pass mark goes from 80 per cent per objective to 100 per cent of everything. Count the partials in your Level 2 report before you count the new controls.

## Is it worth it?

The contract sets the level. If your pipeline needs Level 3, you need it. If it doesn't, Level 2 is a strong, honest position, and the money that Level 3 would cost each year might do more good fixing the partials in your Level 2 report. [Chapter 16](16-choosing-the-level.md) covers the commercial case for going higher than your contracts require; it's a fair choice, as long as it's made with the running cost in view.

## What you actually do

```mermaid
flowchart TB
    accDescr: From Level 2 report to Level 3. List every partial, since each is a Level 3 fail. Sort each one: documentation or evidence gaps are fixed and evidenced over a full cycle; scope edge cases are resolved; technical limits such as legacy OT are replaced, retrofitted, retired or interpreted with the Certification Body early. In parallel, plan the six Level 3 controls, build versus buy and annual cost. All of this feeds a readiness review (zero partials, six new controls operating for a full cycle), then a hybrid Level 2 and 3 reassessment.
    R["Level 2 assessment report"] --> P["List every partial<br/>(each is a Level 3 fail)"]
    P --> CLASS{"For each partial"}
    CLASS -- "documentation or evidence" --> DOC["Fix and evidence<br/>over a full cycle"]
    CLASS -- "scope edge case" --> SC["Resolve scope<br/>(Chapter 7)"]
    CLASS -- "technical limit, e.g. legacy OT" --> LEG["Replace, retrofit, retire,<br/>or agree interpretation<br/>with the CB early"]
    R --> NEW["Plan the six Level 3 controls<br/>build vs buy, annual cost"]
    DOC --> READY["Readiness review:<br/>zero partials, six new controls<br/>operating for a full cycle"]
    SC --> READY
    LEG --> READY
    NEW --> READY
    READY --> HYB["Hybrid Level 2 and 3<br/>reassessment"]
```

**1. List every partial from your Level 2 report.** And every control the assessor commented on, even if it scored full. Those comments are the controls most likely to slip.

**2. Classify each partial.** Documentation, scope, or a technical limit. The first two are usually weeks. The third can be the whole project.

**3. For technical limits, decide early.** Replace, retrofit, retire, or put a proportionate interpretation to your CB before you commit to reassessment. Don't spend a year on the other controls and find out at the practical that the hard one still scores partial.

**4. Cost the six new controls as running costs.** For each: build or buy, one-off cost, annual cost, owner. 3102 first, because it's usually the largest and takes longest to bed in.

**5. Run everything for a full cycle before reassessment.** Level 3 controls are operational. An assessor will want evidence of them working over time, not installed last month.

**6. Book the hybrid reassessment.** You can't move up by assessing only the added controls; it's a full assessment of all 145.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Partials register | Every partial from the Level 2 report, classified, with an owner and a fix | Gap plan, Example C |
| Level 3 cost model | The six new controls: build or buy, one-off and annual cost | Board decision, Chapter 16 |
| Legacy decision record | For each technical-limit partial: options considered, choice, and the CB's view | Assessment, Chapter 12 |
| Readiness review | Evidence that every control is fully met and the new ones have run a cycle | Reassessment booking |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Gap definition | Every Level 2 partial listed alongside the six new controls | "It's five controls" |
| Legacy | A decision on each hard partial, discussed with the CB | Hoping the assessor is lenient |
| 3102 | 24x7 detection and response defined, operating and tested, with coverage reviewed | A monitoring tool installed, alerts unread |
| Cost | Annual running cost known and approved | One-off project budget only |
| Timing | New controls operated for a full cycle before reassessment | Switched on the month before |

## The trap

The first trap is counting controls, not partials. The firm plans a six-control project, delivers it well, and fails Level 3 at reassessment on a Level 2 partial nobody went back to. The report always tells you where the partials are. Read it.

The second is the monitoring tool with nobody behind it. A detection platform is installed and generates alerts. Nobody is on call. The assessor asks what happened to last month's alerts, and the honest answer is "they're in the console". IASME's guidance is clear that it's not enough to define a process; you must show alerts trigger and are investigated. That's what you're paying for, whether in salaries or a service.

The third is treating Level 3 as a one-off. The certificate is won, the budget line for the managed service is quietly cut in year two, and the annual attestation says the controls are maintained. They aren't. [Chapter 12](12-keeping-it.md) covers what breaks between assessments; this is the most expensive way to break it.

## For bid managers

Level 3 is pass or fail on every control and costs money every year to keep. That makes it a real commercial commitment, not a stretch target. If a bid needs Level 3, check with your security lead that the running cost is approved, not just the assessment fee. If it doesn't, don't promise Level 3 "for the market story" without the same check.

If you hold Level 2 from a hybrid assessment, you can say so honestly: "certified at Level 2; Level 3 reassessment planned for [date]". Buyers can accept a Cyber Improvement Plan at their discretion, and a specific, dated plan is much easier to accept than an aspiration. The [MOD's template](https://www.gov.uk/government/publications/cyber-improvement-plan-cip) records the level you hold, the level you'll reach and the date, so the date is the promise. Set it from the partials register, not from the bid deadline.

## A note on frameworks

These are Def Stan 05-138 issue 4 controls, and the framework of record decides what Level 3 means. MOD's mapping document links several of them to NIST SP 800-171 Rev 3 and to the enhanced requirements in SP 800-172. For example, it maps 3102 to 800-171 3.3.1 to 3.3.3 and 3.12.3, and to 800-172 3.6.1e and 3.6.2e. If you already run a NIST-shaped monitoring programme, that's where your evidence will come from. The CIS Controls cover similar ground in their own structure. Part 4 sets out both middle-layer options without picking a winner.

## Aces High corner

> **Notional example.** Aces High Precision, its prices and its CNC machine are fictional. The figures are illustrative and should not be used to budget anything, including a horse.

Aces High has Level 2. Bethan does step 1. The assessment report lists one partial (patch management, because of Dai) and four controls with assessor comments, all fully met but marked "monitor". She does step 2. Three of the four are documentation. The fourth is the managed monitoring service's coverage of the factory segment, which the assessor accepted but described as "new".

Step 3 is Dai. The options, with notional costs:

| Option | One-off | Annual | Notes |
|---|---|---|---|
| Replace Dai with a new CNC machine | £180,000 | Maintenance as now | Eight-month lead time. Fetlock tooling needs requalifying |
| Retrofit a supported controller to Dai | £38,000 | Support contract £2,500 | Programs need converting. The fetlock line stops for three weeks |
| Retire the line, subcontract fetlock machining | None | Margin lost on every joint | Prime A unlikely to approve a new subcontractor for OFFICIAL-SENSITIVE geometry |
| Argue a proportionate interpretation with the CB | None | None | CB two's view: unlikely to score fully met while the vulnerabilities remain |

Step 4 is the six new controls. Aces High already pays for managed monitoring, started for the first assessment. Bethan costs the rest.

| Item | One-off | Annual |
|---|---|---|
| Managed detection and response, already in place | None | £26,000 |
| Threat intelligence, as part of that service | None | £4,000 extra |
| Automated discovery and integrity monitoring (2415, 2425) | £6,000 | £7,000 |
| Service account tooling (2209) | £3,000 | £1,500 |
| Second internet line (4202) | £1,200 | £3,600 |
| Dai retrofit | £38,000 | £2,500 |
| Total | £48,200 | £44,600 |

The finding nobody expected was in the totals. The one partial that cost Aces High Level 3, Dai, turned out to be the largest one-off item but less than a third of the running cost over the certificate's three years (£38,000 against £133,800). The things that make Level 3 expensive are the services that keep it true, not the machine that stopped it. The board approves the retrofit in five minutes. The £44,600 a year takes an hour, and a phone call to Prime A about the Mk 3 Pony.

How the year goes, and whether the retrofit survives contact with Dai, is [Example C](25-example-c-level-2-to-level-3.md).

## Checkpoint

- Have you listed every partial in your Level 2 report, not just the controls Level 3 adds?
- Has each hard partial got a decision, discussed with your CB before you commit?
- Do you know the annual running cost of the six Level 3 controls, and has it been approved?
- Is 24x7 detection and response defined, operating and tested, with alerts investigated?
- Will the new controls have run for a full cycle before reassessment?
- Does your pipeline need Level 3, or would the money do more good at Level 2?

If yes, you know what the last mile costs and whether to walk it. Next: [flowing down to subcontractors](11-flowing-down-to-subcontractors.md).
