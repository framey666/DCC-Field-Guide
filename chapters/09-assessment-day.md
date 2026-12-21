> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 9: Assessment day, or show me the last one

The assessor is on the call. They're friendly, unhurried and very precise. They've read your submission. They have a list. The first item is your patching evidence, and the first thing they say is: "Thanks. Could you share your screen and show me the last critical patch, from release to deployment, on one of the factory PCs?"

Not a policy. Not a report. The last one, now, live.

Assessment day is short compared with everything before it. If the scope is honest and the evidence pack is built, it's mostly a demonstration. If not, it's where you find out. This chapter covers how the two scoring phases actually run, how to prepare people and screens for them, how sampling works, and what to do when something goes wrong in front of the assessor.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [DCC Process Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Process-Guide.pdf) (v1.4) | Theoretical scoring: the assessor reviews answers and evidence and may request clarifications; you can revise and resubmit within the agreed rounds. Practical scoring: a remote "show me" session, plus a site visit if scoping identified one. Outcome is pass or fail. A retry rejoins at the clarification round | Established |
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) (v2.2) | Agree the number and extent of clarification rounds in advance. Tell the assessor early about anything that could hinder the assessment: inductions, staff availability, clearances. If the assessor runs out of time, remaining controls are marked not met. Screenshots requested must be taken promptly. Calls and screenshares may be recorded on your systems | Established |
| Same, "DCC Scoring Guide" | 0, 1 or 2 points per control. Levels 1 and 2: 80 per cent of points per objective and no control at 0. Levels 0 and 3: every control fully met. Level 3 only by a hybrid Level 2 and 3 assessment, which awards Level 2 if only the Level 2 bar is met | Established |
| [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) | Sampling follows GovAssure processes: the CB randomly selects samples, and the assessor may ask for more | Established |
| [DCC Scoping Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Scoping-Guidance.pdf) (v1.3) | Where a control can't be applied to OT, explain why and show alternative measures; the assessor can take the limitation into account | Established |

## Think of it like this

A driving test isn't a quiz about the Highway Code. You've done that already. It's forty minutes of the examiner watching you drive, in real traffic, on roads you didn't choose, with the occasional "pull over on the left when it's safe". They're not trying to trick you. They're checking that what you said you could do, you can do, when they ask.

The theoretical phase was the written test. The practical phase is the drive.

## How the two phases feel

| | Theoretical scoring | Practical scoring |
|---|---|---|
| What the assessor does | Reads your ASR and evidence, question by question | Watches you demonstrate controls working |
| What you do | Answer clarification questions, revise answers, add evidence | Share screens, show configurations, walk records, take screenshots on request |
| Can you fix things? | Yes, within the agreed clarification rounds | No. What you show is what's scored |
| Where | Remote, asynchronous | Remote call, plus site visit if scoped |
| Who needs to be there | Whoever owns the answers being clarified | Principal owners, with access to their systems |
| What can go wrong | Running out of agreed rounds | Running out of time; nobody who can log in to the system being asked about |

The single most useful thing to understand is that the theoretical phase is your last chance to change anything. If a clarification question reveals a gap, that's the moment to fix it and resubmit. IASME's guide allows the assessor to give you time to remediate before the practical, but only if you agreed the number and extent of rounds in advance.

## Preparing for the practical

```mermaid
flowchart TB
    accDescr: Preparing for the practical, in order: agree the plan with the Certification Body, brief the principal owners, check access and MFA tokens, prepare full populations (all leavers, changes, incidents and tickets), sort site visit logistics, do a timed dry run, then the practical session.
    PLAN["Agree plan with CB<br/>rounds, dates, site visit,<br/>time per objective"] --> PEOPLE["Brief principal owners<br/>what they'll be asked,<br/>which screens"]
    PEOPLE --> ACCESS["Check access<br/>accounts, consoles,<br/>MFA tokens to hand"]
    ACCESS --> POP["Prepare full populations<br/>all leavers, all changes,<br/>all incidents, all tickets"]
    POP --> SITE["Site visit logistics<br/>induction, PPE,<br/>escort, clearances"]
    SITE --> DRY["Dry run<br/>one control per owner,<br/>timed"]
    DRY --> DAY["Practical session"]
```

**1. Agree the time, per objective.** The assessor will propose dates. Push back if the time looks short for your scope. Anything not reached is marked not met.

**2. Give each principal owner a run sheet.** Their controls, their evidence index rows, the likely "show me" requests (start with the Expected Evidence notes), and the screens they'll need open.

**3. Check access the day before.** The administrator who can show the firewall rules needs their account, their MFA token and a working laptop. You'd be surprised how often the demonstration fails at the login screen.

**4. Prepare full populations, not samples.** Sampling is random and chosen by the assessor. If they ask for three leavers from the last year, you need the complete list of leavers ready to share, so they can pick. Same for changes, incidents, access reviews, new starters, and anything else counted in records.

**5. Plan the site visit properly.** Site induction, safety equipment, escorts, and any security clearance the assessor needs to pass sensitive areas. Tell the CB about these early; IASME's guide lists them as things that can hold up an assessment.

**6. Do a dry run.** Each owner demonstrates one control to a colleague, against the clock. The first dry run is usually alarming. The second is fine.

## In the room

The assessor is assessing, not auditing you for sport. Most of what makes a practical session go well is plain behaviour.

| Do | Don't |
|---|---|
| Answer the question asked, then stop | Volunteer a tour of everything you're proud of |
| Show the live system | Show a screenshot of the live system |
| Say "I don't know, I'll find out" and then find out | Guess |
| Let the owner speak | Have the security lead answer for everyone |
| Take screenshots immediately when asked, and save them where the assessor says | Promise to send them later |
| Say plainly when something isn't as the ASR says, and why | Hope they won't notice |

The last row matters most. If the assessor finds a discrepancy between the submission and the live system, you can't fix it in the practical phase. What you can do is explain it honestly: when it changed, why, and what's being done. An honest partial is scored as a partial. A discovered concealment changes how the assessor reads everything else.

> **Myth: "The assessor wants to fail us."** IASME's guide asks assessors to judge whether your approach is "proportionate and adequate", and lets them add a point as well as remove one. They're looking for evidence that controls work. Make it easy to find, and they'll find it.

## Sampling

Sampling follows the government's GovAssure approach: the CB picks samples at random, and the assessor can ask for more. Two consequences.

You can't choose the examples. If you've tidied up three leavers' records and the assessor picks the fourth, the fourth is what gets scored. Make every record in the population evidence-grade, or at least know which ones aren't and why.

A weak sample invites a bigger one. If the first sample shows a problem, expect the assessor to ask for more. That's normal, and if the first was an outlier, more samples help you.

## Operational technology on the day

If OT is in your scope, the assessor will probably want to see it, on site. For each OT control you couldn't apply, expect three questions. Why can't it be applied? What have you done instead? How do you know that works?

The Scoping Guide lets the assessor take technical limitations into account. It doesn't say a compensating control scores as fully met. Whether it does is the assessor's judgement against the control's intent. At Levels 1 and 2, a partial on an OT control is survivable if the objective still reaches 80 per cent. At Level 3 it isn't.

## When the result arrives

| Result | What it means | What happens next |
|---|---|---|
| Pass | Certificate issued digitally; valid three years | Annual attestations; keep the archive ([Chapter 12](12-keeping-it.md)) |
| Hybrid: Level 3 bar missed, Level 2 bar met | Level 2 certificate | Close the gaps and reassess for Level 3 ([Chapter 10](10-the-last-mile-to-level-3.md)) |
| Fail | No certificate | Retry from the clarification round if your agreement allows, or stop, fix, and come back later with a fresh conflict of interest check |

Ask the CB for its detailed report either way. IASME's example conflict of interest statement mentions CBs providing "detailed remediation advice for any failed controls" after the assessment. That report is the start of your next plan.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Assessment plan | Rounds, dates, time per objective, site visit details | CB agreement |
| Owner run sheets | Controls, evidence rows, likely demonstrations, screens | Dry run, practical |
| Population lists | Complete records from which samples are drawn | Practical |
| Clarification log | Each question, your response, any resubmitted evidence | Archive |
| Assessment report | The CB's results and remediation advice | Chapter 10, Chapter 12 |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Time | Agreed per objective, with slack | One afternoon for everything |
| People | Each owner briefed, with access checked | Security lead driving every screen |
| Records | Full populations ready for sampling | Three tidy examples |
| Site | Induction, PPE and escort arranged | "We'll sort it on the day" |
| Honesty | Discrepancies explained when found | Discovered by the assessor |
| Afterwards | Report received, gaps owned and dated | Certificate framed, report unread |

## The trap

The first trap is the polished demonstration. The team rehearses the controls they're proud of and has nothing ready for the ones they're not. The assessor asks for the dull ones: the visitor log, the media sanitisation record, the NTP configuration. Rehearse the dull ones.

The second is the absent owner. The person who runs the backups is on holiday on practical day, and nobody else can log in to the backup console. The control can't be demonstrated, so it isn't. Book owners' diaries when you book the assessor's.

The third is fixing things live. Something's wrong on screen, and an eager administrator starts changing it while the assessor watches. Now the evidence doesn't match the submission and the hash, and the change itself hasn't been through change management (2404). Note it, explain it, fix it afterwards through the proper route.

## For bid managers

A DCC certificate is the outcome of an independent assessment that included live demonstration and random sampling, not a form. That's worth saying in a bid. If the result was Level 2 from a hybrid Level 2 and 3 assessment, that's also honest and useful: it tells the buyer you attempted Level 3, and your security lead will know exactly which controls remain.

Don't describe a pending assessment as a certificate. "Assessment booked for March, targeting Level 3" is fine. "Certification in progress" invites a question you'll have to answer.

## A note on frameworks

The assessment scores Def Stan 05-138 issue 4 controls only. If your evidence was built for another framework, the practical session is where it becomes obvious whether you've mapped it properly: the assessor asks about a 05-138 control ID, and your owner needs to know which of their records answers it. An evidence index keyed to 05-138 IDs ([Chapter 8](08-building-the-evidence-pack.md)) is the bridge.

## Aces High corner

> **Notional example.** Aces High Precision, its assessor and its CNC machine are fictional. Dai has asked us to point out that he was not consulted.

Aces High's hybrid Level 2 and 3 assessment has its practical phase over two days: one remote, one on site. The theoretical phase went well. Two clarification rounds, mostly about the rewritten policies and the device count from [Chapter 8](08-building-the-evidence-pack.md).

Day one goes to plan. Rhys demonstrates patching on a factory PC, live, from release to deployment. The assessor samples three leavers from the full list and picks the one whose laptop was retrieved from another company's drawer. The record is complete, down to the date it came back. Bethan allows herself a small smile.

Day two is the site visit. The assessor, in borrowed safety boots, is walked to Dai's new segment. Rhys shows the firewall rules, the one-way transfer station, the scanning step every program file goes through before it reaches Dai, and the removal of the old remote-support tool. Then the documented exception: Windows XP, no patches since 2014, no anti-malware possible, compensating controls listed against each affected control.

The assessor asks the three questions. Why can't it be applied? The controller software only runs on XP, and the machine's maker went out of business in 2017. What have you done instead? Isolation, one-way transfer, scanning, physical access restriction. How do you know that works? Rhys shows the firewall logs: nothing in or out except the transfer station since the segment went live.

The assessor is satisfied that the risk is well managed. But the patch management control asks for vulnerabilities to be remediated, and Dai's aren't, and can't be. Segmentation reduces the exposure; it doesn't patch the machine. The control is scored partially met.

At Level 2, that's fine: every objective is comfortably above 80 per cent and nothing scored zero. At Level 3, every control must be fully met. Aces High misses the Level 3 bar by one control, on one machine, and is certified at Level 2.

The finding nobody expected wasn't the partial. Everyone suspected Dai would be trouble. It was how close the rest came. Everything else in the Level 3 set, including continuous monitoring through a managed service Aces High had started six months earlier, scored fully met. One XP machine, bought in 2009 and running a single production line, stood between an 80-person firm and Level 3. What it would take to close that gap, and whether it's worth it, is [Chapter 10](10-the-last-mile-to-level-3.md).

## Checkpoint

- Have you agreed clarification rounds, practical time per objective and any site visit with your CB?
- Does every principal owner have a run sheet, working access and a dry run behind them?
- Are full populations ready for random sampling?
- For each OT exception, can you answer why, what instead and how you know it works?
- Will you explain discrepancies honestly when they surface, rather than fix them live?
- If you're on a hybrid assessment, do you know what a Level 2 outcome would mean for your contracts?

If yes, you're ready for the drive. Next: [the last mile to Level 3](10-the-last-mile-to-level-3.md).
