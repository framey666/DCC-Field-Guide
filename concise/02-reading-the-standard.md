> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 2: Reading the standard, or there's a CAF in there

Open Table 1 of 05-138 and it looks like a list. There are 148 rows, and it's tempting to start at the top and tick downwards. Then you notice the numbers aren't consecutive, and that the gaps mean something.

An inspector doesn't walk round a house reading the building regulations from page one. They look at the structure, then the stairs, then the fuse box. The table has rooms in it too, and once you can see them the work gets easier to plan, share out and trace.

## The number is an address

Take 2408, screen locking.

| Digits | Meaning |
|---|---|
| 2 | The objective: protecting against cyber attack |
| 24 | The principle: system security |
| 2408 | The control |

A control ending in 00 is the headline, the principle stated as a requirement. The ones after it get specific. 2400 asks for system security. 2401 to 2430 say what that includes.

## Where the CAF comes in

The NCSC's [Cyber Assessment Framework](https://www.ncsc.gov.uk/collection/cyber-assessment-framework) has four objectives, A to D, and fourteen principles beneath them. 05-138 has the same four, and nearly the same principles. The standard doesn't say so. The numbering does. (My observation. The MOD's mapping supports it.)

| 05-138 | CAF | What it covers |
|---|---|---|
| 11 to 14 | A1 to A4 | Governance, risk, assets, supply chain |
| 21 to 26 | B1 to B6 | Policy, identity, data, systems, resilience, people |
| 31, 32 | C1, C2 | Monitoring, and going looking |
| 41, 42 | D1, D2 | Response, recovery, lessons |
| 00, 15, 27 | None | Cyber Essentials, physical security, personnel security |

So 2408 lives in B4, and when an assessor says "let's talk about B2", they mean the 22 rows.

## What each one gives you

The CAF describes outcomes. It tells you what good looks like for, say, privileged access, and leaves the rest to you. 05-138 takes that shape and hangs specific controls on it. The MOD's [mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) ties 46 of the 148 controls directly to a CAF principle or outcome. Those are mostly the headlines and the controls just beneath them. The other 102 have no CAF reference. They're detail, such as lockouts, screen locks and time servers. (Established, by count.)

I use the two for different jobs.

**Use the CAF outcome to ask whether it works.** Fifteen monitoring controls can each be ticked and still not add up to noticing an intruder. The outcome is the question that catches that.

**Use the 05-138 control to say what's required.** It's the thing that's certified, so it's the thing that everything traces to.

That's also a good way to share the work out. Give each principle an owner, not each control. There are seventeen principles, counting physical, personnel and Cyber Essentials, and a good few of them belong outside IT.

## Mind the version

The MOD's mapping points at CAF version 3.1. The NCSC [published version 4.0](https://www.ncsc.gov.uk/collection/cyber-assessment-framework/changelog) in August 2025. Most of the outcomes kept their names and numbers. Some didn't, and one of those will catch you.

| ID | In version 3.1 | In version 4.0 |
|---|---|---|
| A2.b | Assurance | Understanding threat |
| A2.c | Doesn't exist | Assurance |
| A4.b | Doesn't exist | Secure software development and support |
| C2 | Proactive security event discovery | Threat hunting |

(Established, from the two versions.) The MOD maps control 1205, assurance, to A2.b. In the current CAF, A2.b is about something else. Nothing is wrong with either document. They've just moved apart, and a register that says "CAF A2.b" without a version number is now ambiguous.

This is the first rule of traceability, and it applies to every framework in this book. **An ID without a version isn't a reference.**

## Where the standard does give a number

Mostly it says what, not how. Sometimes it's more precise. The lockout control, 2214, sets a limit of ten failed attempts and a minimum lock of 15 minutes. Exercises (4103) and recovery plan tests (2503) are at least annual. Vulnerability scans (2402) are monthly.

Mark those rows. When a number is in the standard, it's the floor, and nothing further down gets to be weaker. A baseline that locks after five attempts is fine. A baseline that locks after twenty isn't, however respectable its publisher.

**More in the full book:** [the standard underneath](https://framey666.github.io/DCC-Field-Guide/04-def-stan-05-138-issue-4/).
