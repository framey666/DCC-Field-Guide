> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 15: Measurable, not bland, or ten sentences that score nothing

Every bid library has them. "We take security extremely seriously." "Appropriate monitoring is in place." "We follow industry best practice." They are written with good intentions, they offend nobody, and an experienced evaluator scores every one of them at zero, because none of them can be checked.

They're also risky. If your tender response becomes part of the contract ([Chapter 13](13-the-hierarchy-of-requirements.md)), a sentence nobody can measure is a promise nobody can prove you kept. That's fine until something goes wrong, and then it's an argument about what "appropriate" meant.

This chapter takes ten common bid phrases and rewrites each one with a named control, a metric and an owner. Like the rest of Part 3, it stands on its own.

> **If you've come straight here.** The MOD's cyber standard for suppliers is Def Stan 05-138 issue 4. Its controls have four-digit IDs, such as 2405 for patch management, and Defence Cyber Certification (DCC) is the independent certificate that shows you meet them at a level from 0 to 3. Naming a control ID in a bid tells the evaluator exactly which requirement you mean. Any unfamiliar term is in the [Glossary](29-glossary.md).

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), Table 1 | 148 controls, each with an ID, a title and the levels at which it applies | Established |
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) v2.2 | Each assessment question lists the "Expected Evidence" an assessor will look for | Established |
| [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf) | A current DCC certificate at the required level or higher satisfies the 05-138 requirement under DEFCON 658 | Established |
| [Secure by Design, Chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/05-supply-chain/) | The buyer's side of this chapter: turning vague contract requirements into measurable ones, each with how it will be verified | Companion book |

There's no MOD rule that says bid answers must be measurable. It's simply how evaluators score: a claim they can check beats a claim they can't. (Author's view, from the way tender evaluation works. Check the marking scheme in your ITT, which often says so in its own words.)

## Think of it like this

Two builders quote for your kitchen. One says "high-quality workmanship, finished to a professional standard". The other says "worktops level to within 2 mm over 3 m, tiling grouted within 48 hours of fixing, and I'll be on site every day myself".

You know which one you can hold to it. So does the evaluator.

## The rule of three

A measurable bid sentence has three parts.

| Part | What it is | Why it scores |
|---|---|---|
| Named control | The 05-138 control ID, or the certificate that covers it | Tells the evaluator exactly which requirement you mean |
| Metric | A number, a frequency or a timescale | Can be checked, by them or by an assessor |
| Owner | A role, not a department | Shows someone will notice if it slips |

Add the evidence you'd show if asked, and you've written the answer your security team will thank you for at handover ([Chapter 17](17-the-handover.md)).

## Ten phrases, rewritten

The metrics below are illustrative. Use the numbers you can actually evidence today. A modest number you can prove beats an impressive one you can't.

| Bland | Measurable | Control | Owner |
|---|---|---|---|
| "We take security extremely seriously." | "We hold DCC Level 2 (certificate number, expiry date), covering all business-critical operations of the legal entity named in this bid." | DCC certificate, under ISN 2026/02 | Security lead |
| "We follow industry best practice." | "Our framework of record is Def Stan 05-138 issue 4, independently certified through DCC. Where you ask about other frameworks, we map to them from 05-138." | All | Security lead |
| "Appropriate monitoring is in place." | "Security events from endpoints, cloud services and firewalls are monitored 24x7 by a managed detection and response service. High-severity alerts are triaged within 30 minutes; we review a monthly report." | 3100, 3101 or 3102, 3104 | IT manager |
| "We patch regularly." | "Critical and high-risk security updates are applied within 14 days of release on all in-scope devices. Compliance is reported monthly against the asset register; exceptions are documented with compensating controls." | 2405, 2402, 1300 | IT manager |
| "All staff receive security training." | "All staff complete security training within 30 days of joining and threat-focused refresher training annually. Completion was 97% last year; phishing simulations run quarterly." | 2602, 2605 | HR manager |
| "Access is on a need-to-know basis." | "Access to project data is granted by role and reviewed quarterly by the project lead. Leavers' accounts are disabled on their last working day. Privileged accounts are separate and protected by multi-factor authentication." | 2205, 2203, 2201, 2702 | IT manager, project lead |
| "All data is encrypted." | "Data is encrypted in transit on all networks we control, and at rest on all laptops and mobile devices, with approved cryptography. Our one exception is an isolated production machine, documented with compensating controls." | 2302, 2308, 2317, 2318 | IT manager |
| "We have a business continuity plan." | "Our response and recovery plans are exercised annually. Backups are protected from tampering, and a restore of a critical system is tested each quarter, with the time to restore recorded." | 4101, 4103, 2505 | Operations manager |
| "Our supply chain is managed." | "Each subcontract that receives MOD information has its own Risk Assessment and carries DEFCON 658 at the resulting level. We check each subcontractor's certificate before award and track expiry dates." | 1400, 1401; DEFCON 658 | Commercial manager |
| "We will comply with all applicable security requirements." | "We accept DEFCON 658 at the level in the ITT, DEFCON 660, and the Security Aspects Letter for this work. Our named security lead is accountable for compliance and is the point of contact for incidents." | Contract conditions | Managing director |

Sources: control IDs from [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), Table 1. Wording is the author's; the standard's text is not reproduced. The 14-day patching figure is the Cyber Essentials requirement for critical and high-risk updates, which every DCC level above 0 includes through control 0001.

A word on the first row. Once you hold DCC, it answers the organisational question in one line. Don't then fill 400 words restating controls the certificate already covers. Use the space for what the certificate doesn't cover: how you'll secure this particular delivery.

## What you actually do

1. **Search for the bland words.** Run a search of your answer library and draft for "appropriate", "comprehensive", "best practice", "regularly", "seriously", "industry-leading", "fit for purpose" and "where possible". Each hit is a candidate.

2. **Find the control.** For each sentence, ask your security lead which 05-138 control it's really about. If there isn't one, ask whether the sentence is about the organisation (DCC covers it) or the solution (it needs its own measurable commitment).

3. **Find the number you already have.** Ask the control owner what they measure today. Patch compliance, training completion, time to disable leavers, restore times. Use the real number. If nobody measures it, that's a finding, not a reason to invent one.

4. **Name the owner by role.** Not "the IT department". The IT manager. Not "HR". The HR manager. A role will survive staff turnover; a department will absorb blame without noticing.

5. **Check it against the evidence.** Could the owner show an assessor proof of this sentence tomorrow? If not, rewrite it until they could, or make it a dated plan.

6. **Cut what the certificate already says.** If you hold DCC at the required level, quote it once and spend the words elsewhere.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Measurable answer library | Rewritten answers, each with control, metric, owner and evidence source | Every bid |
| Metrics register | The numbers you quote, where they come from and when they were last checked | Bid reviews, handover |
| Bland-word checklist | The search terms and what to do with each hit | Bid review |

The metrics register matters most. A number in a bid is only as good as its date. If you quote 97% training completion, someone needs to know it was 97% last quarter, from which system.

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Control | Each security sentence maps to a control ID or the certificate | "Our approach is comprehensive" |
| Metric | Real numbers with a date and source | Invented or aspirational numbers |
| Owner | Named role | "The team" |
| Length | Short, because the certificate covers the basics | 500 words restating the obvious |
| Library | Bland phrases retired | Bland phrases in active use |

## The trap

The first trap is the invented metric. Under pressure to be measurable, someone writes "all critical patches within 48 hours" because it sounds good. Now it's in the contract, and the real figure is 11 days. A measurable lie is worse than a bland truth, because it's easy to catch.

The second is over-specifying. "AES-256 on all systems." It's measurable, and it may be untrue for one machine, one legacy system or one supplier. Name the standard ("approved cryptography", control 2318) and the exceptions, rather than the algorithm.

The third is measuring the organisation when the question is about the solution. Customers increasingly ask how the thing you're delivering will be secured, not how your company is run. DCC answers the second. The first needs its own measurable commitments, and that's the subject of Part 4.

## For bid managers

If you only change one habit, make it this: before any security sentence goes into a bid, ask "which control, what number, whose name?" If any of the three is missing, the sentence isn't finished.

And keep the metrics register with the bid, not in someone's head. When the customer asks for evidence in month nine, you'll want to know where 97% came from.

## A note on frameworks

The control IDs in this chapter are from Def Stan 05-138 issue 4, the only framework DCC certifies. If a customer asks for NIST SP 800-171 or CIS Controls references, give them as a mapping from your 05-138 controls, using the MOD's [mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) where it covers them. Don't say you've "adopted" a framework you haven't been certified against.

## Aces High corner

> **Notional example.** Aces High Precision and its metrics are fictional. The 97% is also fictional, which, as we'll see, was nearly a problem.

Gethin, Aces High's bid manager, is rewriting the security section of the Mk 3 Mechanical Pony bid. He's taken the paragraph from [Chapter 13](13-the-hierarchy-of-requirements.md) apart and is working through the ten phrases with Rhys, the IT manager, and the owners of each control.

Most rows go well. Patching: Rhys pulls the last three monthly reports. 96%, 98%, 97% within 14 days, with Dai's documented exception. Monitoring: the managed service's monthly report gives triage times. Training: HR has the completion list. Backups: the quarterly restore test is in the evidence pack from the DCC assessment.

Then they reach access. Gethin's draft says "Leavers' accounts are disabled on their last working day." It's a common line and it sounds reasonable. He asks Rhys for the number.

Rhys doesn't have one. He knows accounts are disabled when IT is told. He doesn't know how long it takes IT to be told. So he goes back through the last twelve leavers, comparing each last working day in the HR system with the date the Google Workspace account was suspended.

The median gap is nine days. The longest is 23.

The reason is mundane. HR tells the payroll bureau about leavers at the monthly payroll cut-off. The payroll bureau sends a monthly report to Aces High's finance team. Finance forwards it to IT. Nobody designed it that way. It's just how the leaver form travels.

The DCC assessment had sampled leavers and found them disabled, because it checked whether accounts were disabled, not how quickly. Control 2702 was scored as met. The process worked, eventually.

The finding nobody expected was that the act of writing a measurable bid sentence found a gap the certification hadn't. The bland version, "access is removed promptly when staff leave", would have gone into the bid unchallenged, and into the contract, and nobody would have measured it until a leaver with nine days of access did something regrettable.

The fix takes a week. HR now emails IT on the day a resignation is accepted, and IT schedules the suspension for the last working day. Rhys checks the next three leavers. Same day, every time. The bid sentence stays as Gethin wrote it. This time, it's true.

The metrics register gets a new line: leavers disabled on last working day, source HR and Workspace audit log, checked monthly, owner IT manager.

## Checkpoint

- Have you searched your bid library for bland words and rewritten the hits?
- Does every security sentence name a control or the certificate, a metric and an owning role?
- Are your metrics real, dated and sourced, with a register to prove it?
- Have you avoided over-specifying where an exception exists?
- Have you used the space the certificate frees up for how you'll secure this delivery?

If yes, your security section scores on substance. Next: [choosing the level](16-choosing-the-level.md).
