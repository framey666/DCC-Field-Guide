> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

> **Part 4 is the author's view.** Facts are sourced and labelled. The method is opinion. On the choice of middle layer, the book deliberately picks no winner.

# Chapter 22: Building the canonical technical control set, or from Def Stan to registry key

At the top of the stack sits a control that says, in effect, "lock idle sessions". At the bottom sits a Windows setting with a number in it. Between them, in most organisations, there's a gap. The policy says one thing, the build says another, and nobody can trace a setting on a laptop back to the requirement it's meant to satisfy.

This chapter is about closing that gap. It isn't a fixed list. It's a method for building a technical control set with three layers, each tracing to the one above, so that any setting in your estate can be followed up to a 05-138 control and any 05-138 control can be followed down to the settings that evidence it.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) | Requires secure configuration (2401) and baseline configurations and inventories (2418), among others | Established. IDs only |
| [MOD mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) (v1) | Maps 05-138 to NIST SP 800-171 Rev 3, including 2418 to 3.4.1 and 3.4.2 (baseline configuration and configuration settings). Has no CIS column | Established |
| [CIS Controls v8](https://www.cisecurity.org/insights/blog/18-is-the-new-20-cis-controls-v8-is-here) | 18 Controls and 153 Safeguards, in three Implementation Groups: IG1 has 56, IG2 adds 74, IG3 adds 23. Prioritised using the Community Defense Model, which maps Safeguards to MITRE ATT&CK techniques | Established (v8.1 keeps the same structure) |
| [CIS Implementation Group 1](https://www.cisecurity.org/controls/implementation-groups/ig1) | IG1 is "essential cyber hygiene", 56 Safeguards | Established |
| CIS Controls Safeguard 4.1 | Establish and maintain a secure configuration process: the point where CIS Controls hand over to CIS Benchmarks | Established |
| [NIST SP 800-171 Rev 3](https://csrc.nist.gov/pubs/sp/800/171/r3/final) | 97 requirements, tailored from the 800-53B Moderate baseline, scoped to Controlled Unclassified Information | Established ([Chapter 21](21-if-you-want-nist-use-800-171.md)) |

None of these sources describes a three-layer stack. That's my framing. The pieces are all real and public.

## Think of it like this

Building regulations say a staircase must be safe. The approved document says how: maximum rise, minimum going, handrail height. The joiner's cutting list says this stair, in this house, has 13 risers at 200 mm.

Regulation, approved document, cutting list. Each one answers "how, exactly?" for the one above. An inspector can start from any line on the cutting list and find the rule it satisfies.

That's the stack. 05-138 is the regulation. The middle layer is the approved document. Platform benchmarks are the cutting list.

## The three layers

```mermaid
flowchart TB
    R["Layer 1: framework of record<br/>Def Stan 05-138 issue 4<br/>What must be true. Certified by DCC"]
    M["Layer 2: middle layer<br/>NIST SP 800-171 or CIS Controls<br/>How, in technical terms. Pick one"]
    B["Layer 3: platform baselines<br/>CIS Benchmarks or vendor baselines<br/>Exact settings for each platform"]
    E["Your estate<br/>Laptops, servers, cloud tenancies, network kit"]
    E -- "configured to" --> B
    B -- "traces to" --> M
    M -- "traces to" --> R
```

| Layer | Question it answers | Example | Owner |
|---|---|---|---|
| 1. Record | What must be true? | 05-138 control 2408, screen locking | Security lead |
| 2. Middle | What does that mean technically? | 800-171 3.1.10, or CIS Safeguard 4.3 | Security lead with IT |
| 3. Baseline | What exact setting, on this platform? | Windows: lock after 900 seconds or fewer of inactivity | IT, per platform |

Layer 1 is fixed: it's 05-138 issue 4 ([Chapter 19](19-one-framework-of-record.md)). Layer 3 is whatever platforms you actually run. Layer 2 is a choice.

## The middle layer: two honest options

The book presents both options and doesn't pick one. That's a deliberate decision by the author, and may be revisited. Here are the pros and cons as I see them.

| | NIST SP 800-171 | CIS Controls |
|---|---|---|
| Best when | NIST is contractually required, or you do US work with CUI | You want threat-ranked priorities and a direct route to configuration |
| Shape | 97 requirements, fixed. No sizing | 153 Safeguards, sized by Implementation Group (IG1 to IG3) |
| How it was built | Tailored from the 800-53B Moderate baseline | Prioritised by the Community Defense Model, mapped to ATT&CK |
| Route to settings | Through 3.4.1 and 3.4.2 (baseline configuration and settings) | Through Safeguard 4.1, straight into CIS Benchmarks, same organisation |
| MOD mapping | Yes: 124 05-138 controls mapped | No CIS column. You map it yourself |
| Route to 800-53 | Derived from it | CIS publishes a mapping to 800-53 |
| Weakness | Weighted to confidentiality; scoped to CUI; two revisions live (CMMC uses Rev 2) | Not mandated anywhere in UK defence; less familiar to US-facing buyers |
| Familiar to | US primes, CMMC assessors | Security teams, MSPs, auditors in many sectors |

The facts in each cell are sourced above or in [Chapter 21](21-if-you-want-nist-use-800-171.md). The "best when" row is my view.

Two cautions, whichever you choose.

**Keep CIS Controls and CIS Benchmarks distinct.** They're from the same organisation and easily confused. CIS Controls is a set of 153 Safeguards, a middle layer. CIS Benchmarks are configuration guides for specific products, a baseline layer. You can use Benchmarks underneath 800-171. You can use CIS Controls with vendor baselines instead of Benchmarks. They're separate choices.

**Don't run both middle layers.** One is enough. Two means two sets of mappings, two sets of language and the five-spreadsheet problem again ([Chapter 19](19-one-framework-of-record.md)). If a customer wants to see the other, give them a mapping.

## What you actually do

1. **Start from 05-138.** Your control register already exists ([Chapter 19](19-one-framework-of-record.md)). Every technical control in the set must trace to a row on it. No row, no control.

2. **Choose the middle layer, once.** If NIST is in your contracts, 800-171 is the natural fit. If not, weigh the table above. Write down why you chose, so the next security lead knows.

3. **List your platforms.** Every operating system, cloud tenancy, network device family and business application that's in your DCC scope. This is your layer 3 to-do list.

4. **Pick a baseline for each platform.** CIS Benchmarks where one exists. A vendor's security baseline where that's better maintained. Your own documented build where neither exists.

5. **Trace each setting upwards.** For each baseline setting you apply, record the middle-layer item it implements and the 05-138 control it evidences. You don't need to trace every one of hundreds of settings individually; group them by the middle-layer item.

6. **Record deviations, one line each.** Where you can't or won't apply a setting, write why, what you do instead and who accepted it. "Not applied: USB blocking on CMM PC. Vendor software requires a licence dongle. Port restricted to the dongle's device ID."

7. **Handle the platforms with no baseline.** Some things have no benchmark and never will: legacy controllers, embedded devices, bespoke kit. They get a documented exception, compensating controls and, usually, network segmentation. The exception traces to the same 05-138 rows as the baseline would have.

8. **Measure drift.** Use whatever your tools allow to check, regularly, that settings are still what the baseline says. Drift reports are good evidence for 2401 and 2418.

## A worked trace

Four 05-138 controls, followed down to settings on two platforms. The 800-171 column is from the MOD mapping. The CIS Controls column is the author's mapping, because the MOD doesn't publish one. Settings are illustrative.

| 05-138 control | 800-171 Rev 3 (MOD mapping) | CIS Controls (author's mapping) | Example baseline setting |
|---|---|---|---|
| 2201 Multi-factor authentication | 3.5.3 | 6.3, 6.4, 6.5 | Google Workspace: 2-step verification enforced for all users |
| 2214 Repeated unsuccessful logons | 3.1.8 | 4.10 | Windows: account lockout after 5 or fewer failed attempts, not 0 |
| 2408 Screen locking | 3.1.10 | 4.3 | Windows: machine inactivity limit of 900 seconds or fewer, not 0 |
| 2418 Baseline configurations | 3.4.1, 3.4.2 | 4.1, 4.2 | The baseline itself, applied through MDM or group policy, with deviations recorded |

Read across any row and you can answer an assessor in 05-138, a US prime in NIST or an MSP in CIS terms, all with the same evidence.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Middle-layer decision | Which option, and why | Governance, future security leads |
| Platform list | Every in-scope platform and its chosen baseline | IT build standards |
| Trace table | 05-138 to middle layer to baseline, grouped | DCC evidence, customer questions |
| Deviation register | One line per setting not applied | Assessment, risk register |
| Exception register | Platforms with no baseline, with compensating controls | Assessment, Level 3 planning |
| Drift reports | Regular checks that settings hold | Evidence for 2401 and 2418 |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Traceability | Every setting group traces to a 05-138 row | Settings applied "because the benchmark says so" |
| Middle layer | One, chosen and written down | Both, or neither |
| Baselines | One per platform, maintained | One for Windows, nothing for cloud |
| Deviations | One line each, with owner | Silent |
| No-baseline kit | Exception, compensating controls, segmentation | Ignored, or claimed as compliant |

## The trap

The first trap is benchmark worship. Applying every setting in a benchmark, at its highest level, without asking whether each one answers a threat or requirement. You'll break things, and still not be able to explain why each setting is there. Benchmarks have levels for a reason; choose the one that fits.

The second is the missing middle. Organisations jump from 05-138 straight to benchmark settings. It works until someone asks a question in NIST or CIS terms, and then there's nothing to look along.

The third is pretending legacy kit is compliant. The machine with no benchmark gets left off the platform list, or marked "compliant" because nobody can check. It's the one that fails your assessment ([Chapter 9](09-assessment-day.md)).

## For bid managers

When a customer asks how the solution will be configured securely, this stack is the answer. "Configured to [named baseline] for each platform, with deviations recorded and traced to Def Stan 05-138 controls, mapped to [800-171 or CIS] where you need it." That's measurable, traceable and testable ([Chapter 15](15-measurable-not-bland.md)).

## A note on frameworks

The record is 05-138 issue 4. The middle layer is 800-171 or CIS Controls; the book doesn't pick. 800-53 has no layer of its own ([Chapter 20](20-why-we-follow-800-53-says-nothing.md)). Using US frameworks here isn't a weakness: the UK has no public framework with this technical depth, and the MOD itself maps 05-138 to NIST.

## Aces High corner

> **Notional example.** Aces High Precision, its estate and its CNC machine are fictional. Dai remains unbenchmarked, and, he would like it known, unbothered.

Rhys, the IT manager, builds Aces High's technical control set over a month. He chooses 800-171 as the middle layer, because Prime C's US work already needs it ([Chapter 21](21-if-you-want-nist-use-800-171.md)), and writes down that CIS Controls was the close alternative and why.

His platform list has eleven entries. Windows 11 laptops, Windows Server, Google Workspace, the AWS drawing portal, the firewall family, the Chromebooks used by Ffion and the shop floor, the quality-lab NAS, the CMM PC, Dai, Dai's retrofit controller (once fitted), and the one-way transfer station.

For seven of them, there's a CIS Benchmark. For the firewalls and the NAS, the vendors publish hardening guides, which Rhys uses instead. That leaves two.

The CMM PC runs Windows XP, like Dai, because the measuring machine's software does. There's no maintained benchmark for it. Dai has none either: his controller software isn't covered by any baseline, and XP's own benchmarks were archived long ago. Both go on the exception register, with segmentation, one-way transfer and physical restriction as compensating controls, each traced to the same 05-138 rows a baseline would have evidenced.

(On a factory floor like this one, [IEC 62443](https://syc-se.iec.ch/deliveries/cybersecurity-guidelines/security-standards-and-best-practices/iec-62443/), the industrial control systems series, may also apply, with its zones and conduits. It's not a middle-layer option, and its security levels are not DCC levels. Author's view.)

Then Rhys runs the first drift report on the Windows 11 laptops. All but two match the baseline. The two that don't are the finance director's laptop and his own.

The finding nobody expected was not the legacy kit. Everyone knew about Dai, and now about the CMM PC. It was that the people with the most authority to approve exceptions were the ones whose machines had quietly drifted. The finance director had asked for screen lock to be relaxed for presentations. Rhys had disabled a setting to test something in 2025 and forgotten.

Both are put back. The finance director's request goes on the deviation register as declined, with a note: use presentation mode. Rhys adds himself to the drift report's escalation list, which, he admits, is a little awkward.

## Checkpoint

- Does every technical control trace to a row on your 05-138 register?
- Have you chosen one middle layer and written down why?
- Does every in-scope platform have a named baseline, or a documented exception?
- Are deviations recorded one line each, with an owner?
- Do you measure drift, and act on it, including on senior people's machines?

If yes, you can follow any setting up to the standard, and any control down to the estate. That's the end of Part 4. Part 5 puts it all together in worked examples, starting with [the lost bid](23-example-a-the-lost-bid.md).
