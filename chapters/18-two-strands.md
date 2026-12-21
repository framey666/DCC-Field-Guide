> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

> **Part 4 is the author's view.** Parts 1 to 3 describe what the MOD and IASME require, with sources. This part is opinion: how I think suppliers should handle frameworks and the technical control set. Where a fact is involved, it's sourced and labelled. Everything else is a position you're free to disagree with.

# Chapter 18: Two strands, or a clean kitchen doesn't make the food safe

A supplier holds DCC Level 3. Its policies are tidy, its staff are vetted, its monitoring runs round the clock and its evidence pack is a thing of beauty. It delivers a software update for a vehicle system. The update has a hard-coded maintenance password, published in the user manual.

Nothing in the certificate was wrong. The certificate was about the supplier. The password was about the product.

This chapter separates two questions that contracts, bids and security teams routinely blur. Is the organisation trustworthy? And is the thing it delivers secure? They need different evidence, different owners and, I'll argue, different frameworks.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) and [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A | The standard applies to the supplier's organisation: business-critical operations across the legal entity. Para 1.7: it doesn't replace other Defence or government security requirements | Established |
| [CSM guidance](https://www.gov.uk/guidance/cyber-security-model) (10 Dec 2026) | "Where assurance is required for specific products, systems, services, programmes or Defence information, additional security, assurance and governance requirements may apply" | Established |
| [Secure by Design, Chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/05-supply-chain/) | Distinguishes organisational assurance (the supplier) from capability assurance (what's being built) | Companion book |

The MOD says it plainly: DCC is organisational. Products and systems may carry their own requirements on top. The rest of this chapter is about what that means in practice. (Author's view from here.)

## Think of it like this

A restaurant has a five-star food hygiene rating. The kitchen is clean, the fridges are at the right temperature, the staff wash their hands and the records are in order. That rating tells you a great deal about the restaurant.

It tells you nothing about whether tonight's special contains peanuts. For that you ask about the dish.

DCC is the hygiene rating. Solution security is the question about the dish.

## The two strands

| | Strand 1: supplier assurance | Strand 2: solution security |
|---|---|---|
| The question | Is the organisation trustworthy? | Is the thing delivered secure? |
| What's assessed | The business: governance, people, IT, sites, suppliers, resilience | The product, system or service: its design, build, configuration and support |
| Framework of record | Def Stan 05-138 issue 4 | Def Stan 05-138 issue 4 as the index, with a technical middle layer and platform baselines underneath ([Chapter 22](22-building-the-canonical-technical-control-set.md)) |
| Evidence | DCC certificate, scope attestation, evidence pack | Threat model, security requirements, design reviews, configuration, test results |
| How often | Every three years, attested annually | Every release, every change |
| Owner in the supplier | Security lead | Chief engineer or technical design authority, with security |
| Owner on the MOD side | Commercial, through DEFCON 658 | The capability's delivery team, through Secure by Design |
| Where this book covers it | Parts 1 to 3 | This part, briefly, then hands off |

The strands meet in places. A supplier that can't manage its own patching won't patch its product well either. A build server inside the supplier's DCC scope is also where the product is compiled. But meeting isn't the same as being the same thing.

## Why the strands get blurred

Three reasons, in my experience.

**DCC is the only certificate in the room.** A buyer wants assurance. DCC is the one independent, recognised thing a supplier can show. So it gets asked to answer questions it was never designed to answer, like whether a delivered system is secure.

**The CSM is organisational, and buyers want technical detail.** The Cyber Security Model rates the supplier against the contract. A delivery team worried about a specific system wants to say something specific about that system. With no UK technical framework to hand, they reach for whatever they've heard of. Often that's NIST SP 800-53. [Chapter 20](20-why-we-follow-800-53-says-nothing.md) is about why that rarely helps.

**Bid teams answer both questions with one paragraph.** "We hold DCC Level 2 and follow Secure by Design." The first half answers strand 1. The second half answers nothing ([Chapter 15](15-measurable-not-bland.md)).

## What you actually do

```mermaid
flowchart LR
    accDescr: Two strands. Supplier assurance runs from Def Stan 05-138 issue 4 to a DCC certificate. Solution security runs from the threat model and security requirements to a technical control set, then to configuration and test evidence, and feeds the customer's Secure by Design assurance. The strands share build systems, people and suppliers.
    subgraph S1["Strand 1: supplier assurance"]
        A["Def Stan 05-138 issue 4"] --> B["DCC certificate"]
    end
    subgraph S2["Strand 2: solution security"]
        C["Threat model and<br/>security requirements"] --> D["Technical control set<br/>(Chapter 22)"]
        D --> E["Configuration and<br/>test evidence"]
    end
    B -. "shared: build systems,<br/>people, suppliers" .- D
    S2 --> F["Customer's Secure by Design<br/>assurance"]
```

1. **Name both strands in every contract and bid.** For strand 1, quote the DCC level. For strand 2, say what the solution's security requirements are, how they'll be met and how they'll be tested. If the contract doesn't say, ask.

2. **Give each strand an owner.** The security lead owns the certificate. Someone with technical authority over the product owns its security. They talk weekly. They are rarely the same person, and shouldn't have to be.

3. **Don't let strand 1 evidence answer strand 2 questions.** "Our staff are trained" doesn't show the product is secure. "We patch our laptops in 14 days" doesn't show the delivered system has a patching route. Answer each question with evidence from its own strand.

4. **Find where the strands share systems.** Build servers, code repositories, signing keys, test environments, support tools. These sit inside your DCC scope and also determine the product's integrity. Make sure both owners know which they are.

5. **Hand solution security to Secure by Design.** On the MOD side, the capability's security is managed through Secure by Design. Your job is to supply what that process needs: threat models, requirements traced to controls, test evidence. [Secure by Design, Minus the Smoke and Mirrors](https://framey666.github.io/sbd-minus-smoke-and-mirrors/) covers that from the buyer's side, especially its chapters on [defining controls](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/04-define-controls/) and [assurance and testing](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/06-assure-verify-test/). This book won't repeat it.

## What you produce

| Artefact | Strand | Feeds |
|---|---|---|
| DCC certificate and scope attestation | 1 | Every contract and bid |
| Solution security requirements, traced to controls | 2 | Design, test, customer assurance |
| Shared-systems list | Both | Scope, change control, product integrity |
| Two-strand ownership statement | Both | Bids, contracts, governance |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Contracts | Both strands named, with evidence for each | "Supplier shall comply with DCC and follow best practice" |
| Owners | One for each strand, talking regularly | Security lead owns everything, or nothing |
| Evidence | Each question answered from its own strand | Certificate offered as proof the product is secure |
| Shared systems | Listed and owned | Build server nobody thinks of as in scope |

## The trap

The first trap is treating DCC as product assurance. It isn't, and the MOD says so. A Level 3 supplier can ship an insecure product, and a Level 1 supplier can ship a very secure one.

The second is the opposite: treating solution security as unrelated to the organisation. The product is built on the supplier's systems by the supplier's people. A compromised build server or a careless leaver can undo a perfect design.

The third is letting a framework answer a question nobody asked. Strand 2 should start from the threats to the thing being delivered, not from a catalogue. Which is the subject of the next three chapters.

## For bid managers

When a question asks how you'll secure the solution, a DCC certificate is not the answer. Answer with the solution's security requirements, how they trace to controls, and how they'll be tested and evidenced. Then mention the certificate as the foundation underneath.

## A note on frameworks

This whole part is a note on frameworks. The short version: one framework of record for both strands, Def Stan 05-138 issue 4, because that's what DCC certifies and what the MOD maps to. Strand 2 adds a technical middle layer and platform baselines underneath it, all traced back to the record. [Chapter 19](19-one-framework-of-record.md) makes the case.

## Aces High corner

> **Notional example.** Aces High Precision, its products and its build server are fictional. The Mk 3 Mechanical Pony's gait controller is also fictional, though the author would very much like to see one.

Aces High has always been a strand 1 company. It machines parts to drawings. The drawings are the customer's; the parts are metal. Nobody asks whether a fetlock joint is secure.

The Mk 3 Pony changes that. The sensor housings Aces High is bidding for include embedded firmware that reports joint wear to the gait controller ([Chapter 3](03-how-the-level-is-set.md)). For the first time, Aces High would deliver something with code in it.

Gethin, the bid manager, drafts the Mk 3 security section with Rhys, the IT manager. The first draft is all strand 1: certificate, CIP, monitoring, patching. Then Gethin reads the prime's question again. It asks how the firmware's integrity will be assured from build to installation.

They have nothing. Rhys owns IT, not firmware. The firmware is written by Owain, an engineer in the design office, on his own workstation, and compiled with a toolchain he installed himself. It's signed with a key held in a file on the same workstation. The workstation is in Aces High's DCC scope and fully patched, monitored and backed up. It scored perfectly in the assessment.

The finding nobody expected was that the most important strand 2 asset, the firmware signing key, was sitting inside a perfectly certified strand 1 environment, protected exactly as well as a spreadsheet. DCC had checked the workstation. Nobody had asked what was on it.

Bethan, the operations manager, names Owain as the product security owner for the Mk 3 firmware, with Rhys supporting. The signing key moves to a hardware token with two-person release. The bid section is rewritten in two parts: the certificate for the organisation, and a short, measurable account of how the firmware is built, signed and verified. The first part took ten minutes. The second took a week, and is the reason Aces High's answer scored well.

## Checkpoint

- Do your contracts and bids name both strands, with evidence for each?
- Does each strand have its own owner?
- Do you answer solution questions with solution evidence, not the certificate?
- Have you listed the systems both strands depend on, such as build servers and signing keys?
- Do you know what the customer's Secure by Design process needs from you?

If yes, you know which question you're answering. Next: [one framework of record](19-one-framework-of-record.md).
