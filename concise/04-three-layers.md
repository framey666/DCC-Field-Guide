> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 4: Three layers, or from Def Stan to registry key

At the top of the pile is a control about locking idle sessions. At the bottom is a Windows setting with a number in it. In most organisations there's a gap between them. The policy says one thing, the build says another, and nobody can trace the setting on the laptop back to the reason for it.

Building regulations say a staircase must be safe. The approved document gives the maximum rise and the handrail height. The joiner's cutting list says that this stair, in this house, has 13 risers at 200 mm. An inspector can start from any line on the cutting list and find the rule it satisfies.

That's all I'm proposing. A regulation, an approved document and a cutting list.

```mermaid
flowchart TB
    accDescr: The CAF gives the record its shape. Below it are three layers, each implementing the one above. Layer 1 is the framework of record, Def Stan 05-138 issue 4, certified by DCC. Layer 2 is the middle layer, NIST SP 800-171 or CIS Controls, pick one. Layer 3 is platform baselines such as CIS Benchmarks or vendor guides. The baselines configure your estate, and the estate produces evidence, which goes back up to layer 1.
    C["NCSC CAF<br/>The outcome: does it work?"]
    R["Layer 1: the record<br/>Def Stan 05-138 issue 4<br/>What must be true"]
    M["Layer 2: the middle<br/>NIST SP 800-171 or CIS Controls<br/>What that means technically"]
    B["Layer 3: the baselines<br/>CIS Benchmarks or vendor guides<br/>The exact setting, per platform"]
    E["Your estate"]
    C -. "gives it its shape" .-> R
    R -- "implemented by" --> M
    M -- "implemented by" --> B
    B -- "configures" --> E
    E -- "evidence, held against the 05-138 row" --> R
```

The pieces are real and public. The arrangement is mine. You won't find 800-53 in it, because I don't think it earns a layer.

## Why bother with a middle

You can go straight from 05-138 to a benchmark. People do, and it works until something needs interpreting.

"Securely configure your systems" is too broad to hand to an engineer. A benchmark with hundreds of settings is too detailed to hand to an assessor. The middle layer is the size at which both can have a conversation. It breaks the requirement into pieces somebody can own, and it groups the settings into something somebody can explain. It also means you can answer a customer who thinks in NIST or CIS without starting again.

If your requirement list is short, you don't need it. At Levels 0 and 1, I'd work from 05-138 and Cyber Essentials directly.

## Choosing the middle

There are two honest options.

**NIST SP 800-171** Rev 3 is 97 fixed requirements, already in the MOD's mapping and familiar to US primes. It leans towards confidentiality and has no sizing.

**CIS Controls** v8.1 is 153 safeguards, ranked against real attack techniques and sized in three [Implementation Groups](https://www.cisecurity.org/controls/implementation-groups/ig1), so you know what to do first. It leads straight into configuration. Nothing in UK defence mandates it, and because the MOD's mapping has no CIS column, you build that mapping yourself. My guess is a day or two per level for a first pass. (Assumption.)

I don't pick between them, because the better one depends on facts I don't have and you do. Start at the top and stop at the first row that fits.

| If | Then |
|---|---|
| A contract names NIST, or brings in DFARS 7012 or CMMC | 800-171. Rev 2 for CMMC, Rev 3 for the MOD's mapping. Put CIS Benchmarks underneath if you want CIS's route to settings |
| Nobody mandates NIST, and you want threat-ranked priorities and a route to configuration | CIS Controls, with CIS Benchmarks underneath |
| You only ever need Level 0 or Level 1 | Neither. Work from 05-138 and Cyber Essentials |
| You're at Level 2 or 3 and either would do | Either. Pick one, write down why, and move on |

The worst choice is a quarter spent deciding.

**Don't run both.** Two middle layers means two mappings, two vocabularies and twice the threads to keep unbroken. If a customer wants to see the other one, give them a mapping.

**Don't confuse the two CIS things.** CIS Controls is a set of safeguards, and it's a middle layer. CIS Benchmarks are configuration guides for named products, and they're baselines. Same organisation, separate decisions.

If you do choose CIS Controls, this is how I'd size it.

| DCC level | CIS Controls scope |
|---|---|
| 0 | None |
| 1 | Implementation Group 1, if you want a middle layer at all |
| 2 | Groups 1 and 2 |
| 3 | Groups 1 and 2, plus the Group 3 safeguards a particular control needs |

## Choosing the baselines

List every platform in your DCC scope: operating systems, cloud tenancies, firewalls, business applications, the odd machine in the corner. Each one gets exactly one of these.

| If the platform has | Use |
|---|---|
| A CIS Benchmark that's kept up to date | The Benchmark, at the profile level that suits it |
| A better-kept vendor guide | The vendor guide |
| Neither, but you can configure it | Your own documented build |
| Neither, and you can't | A written exception, with compensating controls |

That last row is part of the method, not a failure of it. The machine quietly left off the list is the one that fails your assessment.

And don't worship the benchmark. Apply every setting at its highest level without asking what each one is for and you'll break things, and still not be able to explain them.

**More in the full book:** [the canonical technical control set](https://framey666.github.io/DCC-Field-Guide/22-building-the-canonical-technical-control-set/), with the whole decision as a flowchart.
