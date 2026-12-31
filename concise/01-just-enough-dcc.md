> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 1: Just enough DCC, or the facts the rest depends on

You could read the standard, four Industry Security Notices and three IASME guides. At some point you should. For the argument in this book you need about ten facts, and here they are. Unless I say otherwise, everything in this chapter is established and linked.

## What it is

DCC is an independent certificate that says a supplier meets the controls in [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) at one of four levels. The MOD owns the standard. IASME runs the scheme. Certification Bodies licensed by IASME do the assessing. A certificate [lasts three years](https://iasme.co.uk/defence-cyber-certification/DCC-Process-Guide.pdf), and you attest at the end of years one and two that it's still true.

It replaces a pile of self-assessed questionnaires, one per contract, that asked the same things in a different order and were rarely checked. Buyers are now told to accept a certificate [at the required level or higher](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf) as meeting the 05-138 requirement in DEFCON 658, the contract condition that brings the standard in.

> **The contract sets the level, evidence wins bids, and scope is the hard part.**

## The contract sets the level

Not your ambition, and not your managing director's conference. The buyer runs a risk assessment on the contract, and the answer is a level from 0 to 3. If you're a subcontractor, your prime is the buyer. If you hold several contracts, [the highest one is your floor](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf).

One exception. During 2026 the MOD [asked every supplier](https://defencedigital.blog.gov.uk/2026/07/13/building-cyber-resilience-in-the-uk-one-step-at-a-time/) to reach Level 0 by 31 December, whatever their contracts said. I read that as a request, not a contract term (assumption). I'd still treat Level 0 as the least you should hold.

## Four levels, 148 controls

| Level | Controls | To pass |
|---|---|---|
| 0 | 3 | All fully met |
| 1 | 101 | 80 per cent of the points in each objective, nothing at zero |
| 2 | 139 | As Level 1 |
| 3 | 144 | All fully met |

The counts are from Table 1 of the standard. The pass marks are from IASME's [Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf), version 2.2. No level has all 148, because a few lower-level controls are swapped for stronger ones as you climb.

> **Level 2 is the wall: breadth. Level 3 is the cliff edge: one partial control and you fall back to Level 2, then pay someone to watch at 3 a.m. to stay there.**

That line is my view, built on the numbers. Going from Level 1 to Level 2 adds 41 controls and touches almost every part of the business. Going from 2 to 3 adds six, but the pass mark jumps to everything, and most of the six are services you pay for every year. (You land on Level 2 only if you've met the Level 2 bar. Miss both and you hold neither.)

## Scope is the business

The old issue 3 asked, in practice, where the MOD's information was and what protected it. Issue 4 asks whether the business can keep operating. The scope is your [business-critical operations](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), across the legal entity that holds the certificate. You decide what those are, and you have to defend the answer.

My test is one line. If it can stop the business, it's in. If it can change something that's in, it's in. That brings in the factory, the payroll bureau's login and the outsourced service desk that can reset an engineer's password.

Draw the line too tightly and [you fail](https://iasme.co.uk/defence-cyber-certification/DCC-Scoping-Guidance.pdf), even if every control inside it is met.

Keep this in mind for later. Most other frameworks draw their scope round something smaller: a system, a service or a type of information. That difference causes more trouble than any difference in the controls.

## What the standard leaves open

Most rows of 05-138 say what must be true, not how. The standard asks for secure configuration. It doesn't say what to set. That's deliberate, and reasonable, and it leaves a gap between the certificate on the wall and the laptop on the desk.

The rest of this book is about filling that gap, and being able to show how you did it.

**More in the full book:** [how the level is set](https://framey666.github.io/DCC-Field-Guide/03-how-the-level-is-set/), [scoping](https://framey666.github.io/DCC-Field-Guide/07-scoping/) and [the last mile to Level 3](https://framey666.github.io/DCC-Field-Guide/10-the-last-mile-to-level-3/).
