> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 13: The hierarchy of requirements, or how a bid line ends up outranking your security policy

It's eleven at night, two days before submission. The bid manager is filling the security section of the tender response. There's a question about protecting customer data, a 500-word limit, and a folder of answers from previous bids. One of them reads well: "All customer data is encrypted at rest and in transit using AES-256 and is held exclusively in the United Kingdom. Our 24/7 Security Operations Centre monitors all systems." It's pasted in. It scores well. The contract is won.

Eighteen months later, someone from the customer asks to see the evidence that all data is held exclusively in the UK. The security lead has never seen the sentence before. Nor has anyone else still working there.

This chapter is for bid managers, and it's written to make sense without the rest of the book. It's not about security telling sales what they can't say. It's about protecting your margin from promises that cost money to keep, and your win rate from answers that experienced evaluators can see through.

> **If you've come straight here.** Defence Cyber Certification (DCC) is an independent certificate, run by IASME for the MOD, that shows a supplier meets the controls in [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) at one of four levels (0 to 3). The contract tells you which level you need. Your security lead will know whether you have it. Everything in Part 3 assumes no more than that. Any unfamiliar term is in the [Glossary](29-glossary.md).

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [Cyber Security Model guidance](https://www.gov.uk/guidance/cyber-security-model) (10 Dec 2026) | The cyber requirements that apply "are determined through the relevant procurement and contractual arrangements". Where DCC is required, the level is identified in procurement or contract documents. For specifics, "refer to your contract" | Established |
| [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), paras 3, 7 to 9 | Security obligations become legally effective only when notified in writing. For OFFICIAL-SENSITIVE or above, that's a Security Aspects Letter (SAL), issued with the ITT or contract. You sign to accept it before work begins. It's reviewed at least annually and changing it needs a contract amendment. Each new contract gets its own SAL | Established |
| Same, paras 17 to 22 | Summarises the standard security conditions: DEFCON 531 (disclosure of information), DEFCON 658 (cyber, applying Def Stan 05-138), DEFCON 659A (SECRET and above), DEFCON 660 (OFFICIAL-SENSITIVE) and DEFCON 76 (work at MOD sites) | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 2.3 | A supplier with contracts at different levels certifies at the highest | Established |
| Your contract's order of precedence clause | Says which document wins when two disagree. Most contracts have one. What it says, and whether your tender response is incorporated, varies | Assumption: check every contract. The MOD's own guidance says to ask your commercial authority |

There's no single published MOD table titled "hierarchy of requirements". The hierarchy below is the author's reading of how these documents fit together. Your contract's order of precedence clause is the authority on your contract.

## Think of it like this

You're building an extension. The planning permission sets what you're allowed to build at all. Building regulations say how it must be built. The architect's drawings say what this extension looks like. Your own taste fills in everything nobody else specified.

Now imagine you told the planning committee, to get permission through, that the extension would be "fully carbon neutral". That sentence is now a condition. It outranks your taste, your budget and your architect. Nobody on the build team was in the room when you said it.

## The hierarchy

```mermaid
flowchart TD
    accDescr: The order of precedence, top to bottom: 1, the contract and DEFCONs (DEFCON 658 brings in Def Stan 05-138); 2, the Security Aspects Letter; 3, the Risk Assessment and Def Stan 05-138, which set the level; 4, the statement of work and work orders; 5, your own policies. Your tender response is often incorporated as a schedule, which gives it contract weight.
    C["1. Contract and DEFCONs<br/>DEFCON 658 brings in Def Stan 05-138.<br/>The order of precedence clause decides conflicts"]
    S["2. Security Aspects Letter<br/>What is sensitive, and at what classification"]
    R["3. Risk Assessment and Def Stan 05-138<br/>Sets the level, and so the DCC certificate needed"]
    W["4. Statement of work and work orders<br/>Scope, deliverables, specific security asks"]
    P["5. Your own policies<br/>Apply where nothing above says otherwise"]
    B["Your tender response<br/>If incorporated, it carries contract weight"]
    C --> S --> R --> W --> P
    B -. "often incorporated as a schedule" .-> C
```

| Level | What it is | What it decides | Who in your firm usually owns it |
|---|---|---|---|
| 1. Contract and DEFCONs | The terms and conditions, including the standard security DEFCONs | That you must meet 05-138 at all, and which document wins a conflict | Commercial or contracts |
| 2. Security Aspects Letter | The customer's statement of what's classified in this work | What must be protected, and how sensitive it is | Security, with the facility security controller if you have one |
| 3. Risk Assessment and 05-138 | The customer's (or prime's) assessment of cyber risk for this contract | Which DCC level you need | Security |
| 4. Statement of work | The description of the job | Specific deliverables, which may include extra security requirements | Delivery, project management |
| 5. Your own policies | What your organisation has chosen to do | Everything the documents above leave open | Security, IT, HR |

Two things follow from that table.

First, each level should fit inside the one above it. A statement of work can add to the 05-138 controls, but it can't ask for less than DEFCON 658 requires. Your policies can be stricter than the contract, but if they're looser, the contract wins and your policy is now wrong. (Author's view of how the documents interact. Established that the contract and SAL bind you.)

Second, and this is the one that catches bid teams: your tender response may not sit at level 5 with your policies. In many contracts it's incorporated, often as a schedule, and then it sits up at level 1 with the contract. (Assumption: true of many contracts, not all. Read the order of precedence clause and the list of contract documents.) A sentence written at eleven at night can outrank the security policy your board approved.

## What you actually do

1. **Read the order of precedence clause before you write a word.** Find out whether your tender response becomes part of the contract, and where it ranks. If it's incorporated, every sentence in the security section is a commitment. Write accordingly.

2. **Get the SAL and the level early.** The SAL comes with the ITT. The required DCC level is stated in the procurement documents. Give both to your security lead in week one, not week five. Most of the cost and risk in a bid's security answers flows from those two documents.

3. **Answer at the level the question is asked.** If the question asks how you meet 05-138 at Level 2, answer with your Level 2 certificate and how you maintain it. Don't volunteer a Level 3 SOC, a UK-only data guarantee or a named encryption algorithm unless the question or the SAL asks for it. Every extra promise is a cost and an evidence burden.

4. **Check every sentence against what you can evidence today.** If you can't show it to an assessor now, either don't write it or write it as a dated plan. "We will achieve DCC Level 3 by March, under an agreed Cyber Improvement Plan" is a commitment you can manage. "We operate at Level 3" is a misstatement if you don't.

5. **Don't reuse answers without checking their origin.** The answer library is useful and dangerous. Every reused paragraph was true for some other customer, some other contract, some other year. Check each one with the person who'll have to evidence it.

6. **Route conflicts upwards, in writing.** If the statement of work asks for something your policies don't do, or the SAL implies controls you don't have, raise a clarification question during the tender. It's cheaper to ask than to discover the conflict in month nine.

7. **Hand over what you promised.** Everything in the submitted response that carries contract weight goes to the security team as a list, with owners. That's [Chapter 17](17-the-handover.md).

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Precedence note | One paragraph per bid: is the response incorporated, and where does it rank? | Bid review, security sign-off |
| Requirements extract | The DEFCONs, SAL aspects, DCC level and any security asks in the statement of work, in one list | Security lead, answer drafting |
| Security commitments list | Every security sentence in the submitted response, with an owner and evidence status | Handover ([Chapter 17](17-the-handover.md)) |
| Clarification log | Questions raised on security conflicts, with the customer's answers | Contract, handover |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Precedence | Checked in week one | Discovered after award |
| SAL and level | With the security lead from the start | Read at the red team review |
| Answers | Each one evidenced today, or a dated plan | Reused from a previous bid unchecked |
| Scope of promise | Matches what was asked | Volunteers extras to score points |
| Conflicts | Raised as clarification questions | Left for delivery to sort out |
| Ownership | Every commitment has a named owner | "Security will handle it" |

## The trap

The first trap is the confident adjective. "Comprehensive", "best-in-class", "industry-leading". Experienced evaluators score these at nothing, and if the response is incorporated, you've promised something no one can measure, which is the worst kind of promise: it's never clearly kept, so it's never clearly safe. [Chapter 15](15-measurable-not-bland.md) rewrites ten of these.

The second is the borrowed specific. The opposite problem: a precise, impressive commitment copied from a bid where it was true. "UK-only data", "AES-256 everywhere", "24/7 SOC". Precise commitments are easy to test. If they aren't true here, the customer will find out.

The third is assuming your policies are the floor. They aren't. The contract is. If the contract asks for more than your policy, you must do more, and your policy needs updating. If you promised more in the bid, the same applies.

## For bid managers

This whole part is for you, but here's the short version for your bid checklist:

- Is the tender response incorporated into the contract, and where does it rank?
- Has the security lead seen the SAL and the required DCC level?
- Can every security sentence be evidenced today, or is it written as a dated plan?
- Has every reused answer been checked by the person who'll evidence it?
- Has every conflict been raised as a clarification question?

## A note on frameworks

The contract's framework is Def Stan 05-138 issue 4, through DEFCON 658. If a statement of work or a customer question names another framework, such as NIST SP 800-171, CIS Controls or ISO/IEC 27001, that's an extra requirement at level 4, not a replacement for 05-138. Answer the question asked, say how it relates to your 05-138 controls, and don't claim to have "adopted" a framework you haven't been certified against.

## Aces High corner

> **Notional example.** Aces High Precision, its bid team and its answer library are fictional. The answer library has asked us to point out that it was only following orders.

Aces High is bidding for the Mk 3 Mechanical Pony: the gait controller and the sensor housings with their firmware. The prime's ITT asks for DCC Level 3, or Level 2 with a Cyber Improvement Plan to reach Level 3 within twelve months. Aces High holds Level 2 and has a retrofit plan for Dai, its Windows XP CNC machine, which is the one thing that stopped it reaching Level 3 last time.

Gethin, the bid manager, has done six of these. He does the precedence check first, as Bethan has asked him to since last year. Clause 3 of the draft contract lists the contract documents in order: the terms and conditions, the SAL, the statement of work, and then "the Contractor's Tender Response, Schedule 7". The response is incorporated. It ranks above Aces High's own policies, which aren't mentioned at all.

He goes through the security section of the draft response with Rhys, the IT manager. Most of it is fine. Then they reach a paragraph from the answer library:

"All customer data is encrypted at rest and in transit using AES-256 and is held exclusively in the United Kingdom. Our 24/7 Security Operations Centre monitors all systems."

Rhys reads it three times.

"All customer data" includes the CNC programs. They go to Dai through a one-way transfer station, and Dai runs Windows XP. It encrypts nothing at rest and never will. "Held exclusively in the United Kingdom" is a question about where Google Workspace and AWS actually keep the data, which nobody has checked against the specific services Aces High uses. And Aces High doesn't have a SOC. It has a managed detection and response service, which is what Level 3 needs, but it isn't a SOC and it isn't Aces High's.

So who wrote the paragraph? Gethin searches the library. It first appeared in 2022, in a bid for a hospital equipment contract, written by a consultant hired for a fortnight. That bid was lost. The paragraph has since been reused in four bids. Two of them were won. Both contracts incorporate the tender response.

The finding nobody expected was that the problem wasn't in the Mk 3 bid. It was in two live contracts, where Aces High had been contractually promising UK-only data, universal AES-256 and a SOC for over a year, and nobody in security knew.

Gethin rewrites the Mk 3 paragraph to say what's true and can be shown: DCC Level 2 held, Level 3 under a dated CIP, encryption in transit everywhere and at rest for all systems except one isolated machine, with the documented exception and compensating controls, and monitoring by a named managed service. It scores slightly lower on the prime's draft marking scheme. It is also defensible.

For the two live contracts, Bethan takes it to the customers, with a proposed contract change and the evidence of what's actually done. One accepts the correction in a fortnight. The other wants a meeting, and Gethin now checks the origin of every library answer before it goes anywhere. The vague cousin of the borrowed specific, and what it costs on the scoresheet, is [Worked example A](23-example-a-the-lost-bid.md).

## Checkpoint

- Do you know, for each bid, whether the tender response is incorporated into the contract?
- Does the security lead get the SAL and the required DCC level in week one?
- Can every security sentence in the response be evidenced today, or is it a dated plan?
- Has every reused answer been traced to its origin and checked?
- Are conflicts between the documents raised as clarification questions?
- Have you checked live contracts for the same reused answers?

If yes, your bid promises sit inside your contract instead of on top of it. Next: [issue 3 versus issue 4 in a bid](14-issue-3-versus-issue-4-in-a-bid.md).
