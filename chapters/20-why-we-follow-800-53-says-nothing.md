> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

> **Part 4 is the author's view.** Facts are sourced and labelled. The recommendations are opinion, and this chapter is the most opinionated in the book.

# Chapter 20: Why "we follow 800-53" says nothing, or a hammer to crack a nut

A statement of work arrives with one line of security in it: "The Contractor shall comply with NIST SP 800-53." No baseline, no tailoring, no list of controls. Just the name of a catalogue with over a thousand entries.

Ask the customer what they meant and you'll usually get one of three answers. "Moderate, probably." "Whatever's appropriate." Or, most honestly, "It was in the template."

I want to be fair to 800-53. It's a serious, carefully maintained piece of work, and in the right hands it's excellent. But in UK defence supply contracts I see it used as a talisman far more often than as a tool. This chapter explains why I think that is, and what to do instead.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| NIST SP 800-53 Rev 5 | A catalogue of security and privacy controls in 20 families. Counted with enhancements, over 1,000 entries | Established. A commonly quoted total is 1,189 including withdrawn items ([ComplianceForge](https://complianceforge.com/announcements/how-many-controls-are-in-nist-800-53-r5)); check against the NIST catalogue |
| [NIST SP 800-53B](https://csrc.nist.gov/news/2020/control-baselines-nist-publishes-sp-800-53b) | Three security baselines (Low, Moderate, High) and a privacy baseline, as starting points to be tailored | Established |
| Same, by count | Low about 149, Moderate about 287, High about 370, privacy about 96, controls and enhancements together | Secondary source ([Secureframe](https://secureframe.com/hub/nist-800-53/baselines)). Verify against 800-53B before quoting |
| NIST SP 800-37 Rev 2 and FIPS 199 | The Risk Management Framework: categorise the system by impact, select the baseline, tailor it, implement, assess, authorise, monitor | Established |
| MOD Secure by Design guidance, as summarised in [Secure by Design, Chapter 4](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/04-define-controls/) | Frameworks such as NIST SP 800-53 or the ISO/IEC 27000 series can be used "to find options" for proportionate controls | Established, via the companion book |

That last row is the right way to use 800-53: as a place to find options. Everything that follows is about what goes wrong when it's used as a requirement instead.

## Think of it like this

You need to put up a shelf. A friend lends you a builder's merchant catalogue: 1,200 pages, every fixing ever made. Useful, if you know you need a 6 mm wall plug for plasterboard. Useless if someone hands you the catalogue and says "comply with this".

Nobody fits every fixing in the catalogue. They choose the ones the wall needs. 800-53 is the catalogue. The wall is your threat and risk posture. Without the wall, the catalogue is just weight.

## Why buyers reach for it

The need is real. I don't think the people writing "comply with 800-53" into contracts are foolish. They're filling a gap.

**The CSM is organisational.** DCC tells a delivery team the supplier is trustworthy. It doesn't let them say anything specific about the system they're buying ([Chapter 18](18-two-strands.md)). They want technical detail.

**The UK has no technical equivalent.** The NCSC Cyber Assessment Framework is outcome-based. Cyber Essentials covers five control themes. ISO/IEC 27002 is guidance, not configuration. Germany's IT-Grundschutz is the nearest European match, and it's rarely used in UK defence. If you want a deep, technical, public control catalogue, the obvious ones are American. (Author's view of the options. Each is a real framework; the judgement of depth is mine.)

**It feels safe.** Everyone has heard of it. It's comprehensive, so nobody can say you left something out. It's used by the US government, so it must be serious. Those are reasons to trust it, not reasons to require it.

So the need is genuine. The tool, in my view, is usually wrong.

## Why it says nothing

**There's no focus until a baseline is named.** "Comply with 800-53" could mean 149 things or over a thousand. Until someone names a baseline, neither side knows what's been agreed.

**Even a baseline is a catalogue, not configuration.** Moderate's controls say what outcomes you need. They don't tell you how to configure a firewall, a Windows server or a cloud tenancy. That's what platform benchmarks are for ([Chapter 22](22-building-the-canonical-technical-control-set.md)).

**It presumes work nobody has done.** 800-53 sits inside the Risk Management Framework. You categorise the system under FIPS 199, select a baseline from 800-53B, then tailor it: removing controls that answer no risk, adding those your threats demand, recording each decision. That's the work that gives 800-53 its point. A contract that names 800-53 without it is asking for the output of a process that never happened.

**It's untraceable.** Without the categorisation and tailoring, nobody can say why a given control is there. Which threat does it answer? Which requirement? The house rule applies: no requirement, no threat, no control. Most "comply with 800-53" clauses fail it on every row.

**It becomes a compliance tax.** Suppliers respond to an untraceable requirement in the only way they can: a large spreadsheet with "compliant" in the last column. It costs money, proves little and crowds out the few controls that actually matter for the system being delivered.

## The strongest case for 800-53

In fairness, here's the best argument on the other side.

Some organisations genuinely need a vast, global control catalogue. Multinationals working across US federal, defence and commercial markets. Organisations already inside FedRAMP or US DoD authorisation. Programmes with a dedicated risk team that will do the categorisation and tailoring properly, and keep it current. For them, 800-53's breadth is a feature, its machine-readable form (OSCAL) is genuinely useful, and its privacy controls are thorough.

My position, stated plainly: resist 800-53 unless you truly need a vast global control framework and have the resources to build a custom control set from a real threat and risk posture. If you have both, use it well. If you lack either, it will be untraceable, and you'll pay the tax without getting the protection.

## What you actually do

1. **When a contract names 800-53, ask which controls.** Raise a clarification: which baseline, which tailoring, and which threats or requirements are behind it? Often the honest answer is that nobody knows.

2. **Find the real requirement.** Ask what the customer is actually worried about. Firmware integrity? Default credentials? Supply chain provenance? There are usually five to fifteen real concerns behind the catalogue.

3. **Offer a traceable alternative.** Propose specific, measurable requirements for those concerns, mapped to 05-138 controls and, where helpful, to named 800-53 controls. That gives the customer the technical detail they wanted without the tax.

4. **If NIST is genuinely required, propose 800-171.** It's already tailored for contractors and needs no categorisation step. [Chapter 21](21-if-you-want-nist-use-800-171.md) makes the case.

5. **If you're already on 800-53, plan the migration.** Either build a custom baseline from 800-53B and tailor it properly, or move to 800-171. The [appendix](28-appendix-800-53-crosswalk.md) has a rough orientation.

6. **Use it as a catalogue, happily.** When you're designing controls for a real threat, searching 800-53 for options is exactly right. That's how the MOD's Secure by Design guidance uses it.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Clarification question | "Which baseline, which tailoring, which threats?" | Tender clarification log |
| Real-concerns list | The customer's actual worries, in their words | Solution security requirements |
| Traceable requirement set | Each concern as a measurable requirement, mapped to 05-138 and named 800-53 controls | Contract schedule, design, test |
| Migration note | For organisations already on 800-53: route chosen and why | Governance |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Contract | Named controls, traced to threats | "Comply with 800-53" |
| Baseline | Named and tailored, with decisions recorded | None, or Moderate untailored |
| Response | Measurable requirements for real concerns | A 287-row spreadsheet of ticks |
| Use | Catalogue to find options | Checklist to complete |

## The trap

The first trap is agreeing. "Comply with 800-53" goes into the contract unchallenged because questioning it feels awkward. Now you've promised something nobody can define, and the customer can interpret it however they like later.

The second is overcorrecting. Refusing to engage with 800-53 at all looks unhelpful and may lose the bid. Engage, but steer: ask for the real concerns, map to the specific controls, offer the traceable version.

The third is the untailored baseline. A customer says "Moderate". You implement all of it without asking which controls matter for this system. You've paid the full tax and still can't say which controls protect against which threat.

## For bid managers

If an ITT says "comply with NIST SP 800-53", raise a clarification question. Ask which baseline and which controls. It's a reasonable question, it shows competence, and the answer will tell you whether the customer has done the work behind the requirement. Don't write "we comply with 800-53" in a response unless your security lead has seen the baseline and agreed you can evidence it.

## A note on frameworks

The framework of record stays Def Stan 05-138 issue 4 ([Chapter 19](19-one-framework-of-record.md)). 800-53 has no layer of its own in the pattern this book recommends. The middle layer is either NIST SP 800-171 or CIS Controls, and both trace back to 800-53 if a customer needs that view: 800-171 is derived from the Moderate baseline, and CIS publishes a mapping to 800-53. Use those routes rather than adopting the catalogue itself.

## Aces High corner

> **Notional example.** Aces High Precision, its prime and its statement of work are fictional. The phrase "comply with NIST SP 800-53" is not fictional and can be found in the wild.

The Mk 3 Pony statement of work from Prime A has a new clause for the sensor housing firmware: "The firmware shall be developed in compliance with NIST SP 800-53."

Owain, the design engineer who now owns firmware security ([Chapter 18](18-two-strands.md)), reads it and goes pale. He has heard of 800-53. He has not read it. Rhys, the IT manager, has read some of it, which is worse.

Gethin, the bid manager, raises a clarification: which baseline, which tailoring, and what are the main concerns for the firmware? The answer comes back in a week. "Moderate baseline."

Rhys counts. Moderate is about 287 controls and enhancements. Many are about organisations, not firmware: personnel screening, physical access, contingency planning for data centres. Applied to a sensor housing that reports joint wear, most of them answer nothing.

Gethin tries again, this time by phone, and reaches the prime's product security engineer. She's apologetic. The clause came from a template the prime uses for US programmes. What she actually needs, for the Mk 3 firmware, is five things: signed firmware with verification at boot, no default or hard-coded credentials, a software bill of materials with each release, a route for reporting vulnerabilities, and a defined patching process for fielded units.

The finding nobody expected was that the prime didn't want 800-53 either. The catalogue had been standing in for five specific concerns that nobody had written down.

Owain and Rhys turn the five into measurable requirements, each mapped to the 05-138 controls they extend and to the specific 800-53 controls the prime's engineer recognises, among them SI-7 for integrity verification, CM-14 for signed components and IA-5 for authenticator management. The prime accepts them as a replacement schedule. The firmware section of Aces High's response is now two pages, traceable, and testable. The 287-row spreadsheet is never built.

## Checkpoint

- When a contract names 800-53, do you ask which baseline, which tailoring and which threats?
- Have you found the customer's real concerns behind the catalogue?
- Can you offer a traceable, measurable alternative mapped to 05-138 and named controls?
- If NIST is genuinely required, have you considered proposing 800-171?
- Do you use 800-53 as a catalogue to find options, rather than a list to complete?

If yes, you're using the catalogue rather than being used by it. Next: [if you want NIST, use 800-171](21-if-you-want-nist-use-800-171.md).
