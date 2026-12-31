> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 7: The trouble with 800-53, or a hammer to crack a nut

A statement of work arrives with one line of security in it: "The Contractor shall comply with NIST SP 800-53." No baseline, no tailoring, no list of controls. Just the name of a catalogue.

Ask the customer what they meant and you'll usually get one of three answers. "Moderate, probably." "Whatever's appropriate." Or, most honestly, "It was in the template."

I want to be fair to 800-53. It's serious, carefully maintained work, and in the right hands it's excellent. But I think that in UK defence supply it's used as a talisman far more often than as a tool.

You need to put up a shelf, and a friend lends you a builder's merchant catalogue with every fixing ever made. That's useful if you know you need a 6 mm plug for plasterboard. It's no use at all if they hand it over and say "comply with this". The wall is your threat and risk posture. Without the wall, the catalogue is just weight.

## Why it can't be traced

**Nobody knows how big the promise is.** The catalogue has 1,014 live controls and enhancements. The Low baseline has 149 of them, Moderate 287 and High 370. (Established: my count, from [NIST's own machine-readable files](https://github.com/usnistgov/oscal-content), release 5.2.0.) Until somebody names a baseline, "comply with 800-53" could mean any of those.

**It presumes work that nobody has done.** 800-53 is one part of NIST's Risk Management Framework. First you categorise the system by impact. Then you pick a baseline. Then you tailor it, taking out what answers no risk, adding what your threats demand, and recording why. That record is the thread. A contract that names the catalogue without it is asking you to trace to a decision nobody made.

**Even a baseline isn't configuration.** Moderate won't tell you how to set up a firewall or a cloud tenancy. After 287 rows you still haven't configured anything.

**So it becomes a tax.** Suppliers respond in the only way they can, with a very large spreadsheet and "compliant" in the last column. It costs money, proves little, and crowds out the handful of controls that would have protected the thing being delivered.

## Why people ask for it anyway

The need is real. DCC tells a buyer about the supplier and nothing about the system. The UK has no public framework with real technical depth. The CAF is outcome-based, Cyber Essentials covers five themes, and ISO/IEC 27002 is guidance. The obvious deep catalogues are American, and 800-53 is the one everybody has heard of. Nobody gets blamed for asking for it.

And some organisations do need it. Multinationals working across US federal, defence and commercial markets. Firms already inside a US federal authorisation. Programmes with a risk team that will do the tailoring and keep it current.

So here's my position, stated plainly:

> **Resist 800-53 unless you truly need a vast global control framework, and have the resources to build a custom control set from a real threat and risk posture.**

Both halves matter. What would change my mind is a UK supply contract that names it with the categorisation, the tailored baseline and the threats attached. Then it isn't a talisman. It's a specification, and you should price it like one.

## When it's in the contract

**Don't just agree, and don't just refuse.** Agree, and you've promised something nobody can define. Refuse, and you look unhelpful.

**Ask three questions.** Which baseline? Which tailoring? Which threats? It's a fair clarification, and the answer tells you whether anyone has done the work.

**Then ask the better one: what are you actually worried about?** My guess is that you'll find between five and fifteen real concerns behind the catalogue. (Assumption.) Write each one as a measurable requirement, mapped to the 05-138 control it extends and, where it helps, to the 800-53 control the customer recognises. Now there's a thread.

And use the catalogue as a catalogue, happily. When you're designing for a real threat and want options, searching 800-53 is exactly right. My quarrel is with the word "comply".

## If you must have NIST

Sometimes there's a US-owned prime, or a clause that won't move. My answer is short. Use NIST SP 800-171.

800-53 is a bolt of cloth and a book of a thousand patterns. 800-171 is a suit off the peg, cut for contractors. NIST built it [from the 800-53 Moderate baseline](https://csrc.nist.gov/files/projects/protecting-controlled-unclassified-information/documents/FAQ/FAQ-SP800-171R3-171AR3.pdf) and did the tailoring itself. (Established.) So it's a fixed set, with no categorisation for you to run. A customer who asked for 800-53 is getting its descendant, not a refusal. And the MOD maps 124 of the 148 controls to it, more than to any other framework in the document.

You'll need the trousers taken up in three places.

| Where it's short | What to do |
|---|---|
| Thin on recovery and resilience | Build those from the 05-138 row, as with backups in Chapter 5 |
| Scoped to systems holding one kind of US government information | Don't let that shrink your DCC scope, which is the business |
| Two revisions in use | Label every link. The MOD's mapping uses Rev 3. CMMC still assesses against Rev 2, which has 110 requirements and different numbers |

At the time of writing, the US has [suspended](https://dodcio.defense.gov/Portals/0/Documents/Library/ImplementingSuspensionCMMC-PhaseII.pdf) the move to compulsory third-party CMMC assessments. The DFARS 7012 clause and self-assessment against Rev 2 still apply. So the suspension changes who checks, not what you implement. Check the current position before you rely on this.

This answers a narrow question: what to use when NIST has to be in the room. It doesn't make 800-171 the better middle layer when nobody has asked for NIST.

## If you're already on 800-53

Perhaps a parent company runs on it, or somebody chose it years ago because it felt safe. My advice is to make every effort to move off it as your working framework.

| Route | Choose it when |
|---|---|
| Build a custom baseline: start from Low, Moderate or High and tailor it properly, one line per decision | You genuinely need 800-53, and have people to keep it current |
| Move to 800-171 | NIST has to stay, but you don't run systems for the US government. I think that's most suppliers |

Either way, re-point your existing evidence at 05-138 rows, then look at what's left over on each side. Controls you have that 05-138 doesn't ask for: keep one if it answers a real risk, and retire it if it doesn't. Controls 05-138 needs that you don't have: usually scope, governance, people and suppliers. Those are your DCC gaps, and scope is the big one, because 800-53 evidence stops at a system boundary.

**More in the full book:** [why "we follow 800-53" says nothing](https://framey666.github.io/DCC-Field-Guide/20-why-we-follow-800-53-says-nothing/), [if you want NIST, use 800-171](https://framey666.github.io/DCC-Field-Guide/21-if-you-want-nist-use-800-171/) and a [rough crosswalk](https://framey666.github.io/DCC-Field-Guide/28-appendix-800-53-crosswalk/) from 800-53 baselines to DCC levels.
