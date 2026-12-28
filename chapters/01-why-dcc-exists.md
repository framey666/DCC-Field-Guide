> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 1: Why DCC exists, or the same questions, answered once

Congratulations. You look after security for a defence supplier, and you have just counted your Supplier Assurance Questionnaires. There is one per contract. Each has its own anniversary, its own Cyber Risk Profile and its own remediation plan, agreed with a different delivery team at a different time. Two primes have sent their own questionnaires as well, which ask the same things in a different order. A third wants a spreadsheet.

None of the answers is wrong, exactly. But nobody has ever checked them, including, if you're honest, you. They were written by whoever was free that week, from whatever was true at the time.

Defence Cyber Certification (DCC) exists because MOD looked at that picture from the other side and saw much the same thing. This chapter explains what came before, why it stopped being enough, and what DCC changes. It also says, early, what DCC doesn't change, because that is where most of the confusion starts.

## What the policy says

There is no single document that says why DCC exists. The reasons are spread across a decade of notices and guidance. The short version is in the table.

| When | What happened | Source |
|---|---|---|
| April 2017 | The Cyber Security Model (CSM) goes into new MOD contracts, tier one only at first. A risk assessment sets a Cyber Risk Profile; each bidder completes a Supplier Assurance Questionnaire (SAQ) | [DCPP Cyber Security Model: Industry Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide), paras 1, 5, 6 |
| October 2017 | The model extends down the supply chain. DEFCON 658 is updated to edition 10/17 | Same guide, paras 1, 22 |
| 2017 onwards | The SAQ is completed by the supplier and repeated annually, for each contract | Same guide, paras 10, 32 |
| August 2022 | MOD publishes an interim risk assessment and SAQ process | [Defence Cyber Protection Partnership](https://www.gov.uk/guidance/defence-cyber-protection-partnership), update history |
| May 2024 | Def Stan 05-138 issue 4 published as an advance informational publication | [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) |
| May 2025 | DCC announced at CYBERUK, delivered by IASME through independent Certification Bodies | [MOD news release](https://www.gov.uk/government/news/mod-works-with-industry-to-ensure-supply-chain-is-cyber-secure); [IASME launch](https://iasme.co.uk/articles/iasme-launches-defence-cyber-certification-dcc-scheme-for-uk-ministry-of-defence-suppliers) |
| December 2025 | CSM v4 required for new risk assessments; annual SAQ reviews resume | [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf) |
| March 2026 | Buyers told to accept a valid DCC certificate at an equal or higher level as meeting the 05-138 control requirement under DEFCON 658 | [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf), paras 5 to 7 |
| May 2026 | MOD asks all industry partners to reach DCC Level 0 by 31 December 2026, and [repeats it in July](https://defencedigital.blog.gov.uk/2026/07/13/building-cyber-resilience-in-the-uk-one-step-at-a-time/). A request, not a contract term (assumption: [Chapter 3](03-how-the-level-is-set.md)) | [One year of DCC](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/) |
| December 2026 | CSM guidance rewritten. DCC becomes the main assurance mechanism; supplier questions in the tool cut right down | [Cyber Security Model guidance](https://www.gov.uk/guidance/cyber-security-model) |

Three phrases from MOD and IASME carry most of the meaning. All are established.

| Phrase | Where | What it tells you |
|---|---|---|
| "a single organisational certification recognised across Defence procurements", replacing multiple contract-specific requirements | [MOD news release](https://www.gov.uk/government/news/mod-works-with-industry-to-ensure-supply-chain-is-cyber-secure) | The target is repetition. One certificate, many contracts |
| Buyers to accept a DCC level "equal to, or greater than" the control level required | [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf), para 5 | The certificate is now contractual evidence, not a nice extra |
| Issue 3 and CSM v3 focused on MOD Identifiable Information; issue 4 and CSM v4 look at whole-organisation security and resilience | [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) | The question moved from "is our data safe with you?" to "will you still be standing?" |

[Secure by Design, Chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/05-supply-chain/) covers the SAQ, CSM v4, how the level is set and the issue 4 level table. This book builds on it rather than repeating it. If any of those terms is new, read that first.

At the time of writing, the CSM guidance says the required DCC level is set in procurement or contract documents, and a buyer may accept a Cyber Improvement Plan where a supplier falls short. Check the current position before you rely on this.

## Think of it like this

You rent out a flat. Each new tenant sends you a form about the boiler: when was it serviced, by whom, is there a carbon monoxide alarm. You fill it in. You're truthful, mostly. Ten tenants later you have ten forms, written over ten years, and two of them disagree about the alarm.

Then the law changes. Instead of the form, you get the boiler checked once a year by a registered engineer, who gives you a certificate. Every tenant gets a copy. Nobody fills in a form, and nobody has to take your word for it.

The SAQ was the form. DCC is the gas safety certificate.

Two things stay the same. The certificate says the boiler is safe. It doesn't say the flat is warm, or that the wiring is sound. And if you swap the boiler, the certificate no longer describes what's on the wall.

## Why self-assessment per contract stopped being enough

The original model wasn't foolish. In 2017, getting thousands of suppliers to answer any security questions at all was progress. But it had four weaknesses, and each got worse as the supply chain grew and the threat changed.

| Weakness | What it looked like | Why it mattered | Status |
|---|---|---|---|
| Repetition | One SAQ per contract, reviewed annually; primes repeating it down the chain | Effort scaled with contracts, not with risk. Answers drifted apart | Established (the process); author's view (the drift) |
| Self-declaration | The supplier answered; the Authority evaluated the answers and any plan | Nobody independently tested whether the answers were true | Established |
| Narrow scope | Issue 3 centred on MOD Identifiable Information | A supplier could protect the data and still be taken down by ransomware on everything around it | Established (the scope); author's view (the consequence) |
| Point in time | Each answer described the supplier on the day it was written | Twelve contracts could hold twelve different snapshots of the same firm | Author's view |

None of this is a criticism of the people who filled in the forms. They were given a process that asked the same questions many times and checked none of them. Most did their honest best. Some copied last year's answer. A few, under bid pressure, described the firm they were planning to be.

The scope point matters most, and it is the one people miss. Under issue 3, the natural question was "where is the MOD data, and what protects it?" A supplier could ring-fence a few systems and answer well. But the attacks that hurt defence suppliers rarely stop politely at the edge of the MOD data. If payroll, email and the factory all go down together, the drawings are safe and the parts still don't ship. Issue 4 asks about the organisation's resilience as a whole, and IASME says it no longer addresses data classification at all. That is a bigger change than the control count suggests, and [Chapter 5](05-issue-3-to-issue-4.md) comes back to it.

> **Myth: "DCC replaces Cyber Essentials."** It builds on it. Every DCC level starts with Cyber Essentials, and Levels 2 and 3 also need Cyber Essentials Plus, renewed annually ([IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89)). Let it lapse and you have a problem at your next annual attestation.

## What DCC changes, and what it doesn't

| | Before (CSM and SAQ) | DCC |
|---|---|---|
| Who says it's true | You | An independent Certification Body, by assessment |
| How often | Per contract, reviewed annually | Once for the organisation: annual attestation, full recertification every three years |
| What it covers | The supplier, through the lens of the contract's MOD data | The organisation and its business-critical operations, against 05-138 issue 4 |
| How it's reused | It isn't. Each contract starts again | One certificate, accepted for any contract at that level or below |
| What it says about your product | Nothing | Still nothing |

Sources: [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89), [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf), [one year of DCC](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/). All established.

The last row is deliberate. DCC is organisational assurance. It tells a buyer you run a well-defended, resilient business. It doesn't tell them the system you're selling is secure. That is capability assurance, and it still has to happen, contract by contract. [Secure by Design, Chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/05-supply-chain/) draws the distinction properly, and Part 4 of this book picks it up.

One certificate also means one scope. Under the SAQ you could, in effect, describe a slightly different firm for each contract. Under DCC there is one boundary, assessed once, and it has to be true for every contract that relies on it. That is the good news and the bad news in one sentence. It's why [Chapter 7](07-scoping.md) is the longest in Part 2.

## What you actually do

This is a theory chapter, so the steps are about orientation rather than evidence. They'll save you time in every chapter that follows.

```mermaid
flowchart TB
    accDescr: Before and after. Before: each contract had its own risk assessment and its own self-declared SAQ. Now: one scope covering the organisation and its business-critical operations is assessed once, independently, against 05-138 issue 4. That gives a DCC certificate at a level, which covers every contract at or below that level.
    subgraph OLD["Before: per contract"]
        RA1["Risk assessment<br/>per contract"] --> SAQ1["SAQ, self-declared"]
        RA2["Risk assessment<br/>per contract"] --> SAQ2["SAQ, self-declared"]
        RA3["Risk assessment<br/>per contract"] --> SAQ3["SAQ, self-declared"]
    end
    subgraph NEW["Now: once per organisation"]
        SCOPE["One scope:<br/>organisation and<br/>business-critical operations"] --> CB["Independent assessment<br/>against 05-138 issue 4"]
        CB --> CERT["DCC certificate<br/>at a level"]
        CERT --> C1["Contract A<br/>at or below level"]
        CERT --> C2["Contract B<br/>at or below level"]
        CERT --> C3["Contract C<br/>at or below level"]
    end
    OLD -. "replaced over time by" .-> NEW
```

**1. List every assurance ask you currently answer.** Every SAQ, every prime questionnaire, every contract with DEFCON 658. Note the level or profile each one states, and its anniversary. Most suppliers have never seen this list in one place.

**2. Find the level each contract actually needs.** Not the level you'd like. The contract, or its risk assessment, sets it. If a contract still quotes an issue 3 profile, ask the buyer for the issue 4 level. [Chapter 3](03-how-the-level-is-set.md) explains why.

**3. Read your old SAQ answers side by side.** Look for the same question answered differently. Each disagreement is either a change nobody recorded or an answer that wasn't true. Both are worth knowing before an assessor finds them.

**4. Note where your old answers relied on a ring-fence.** If an answer was true only because "MOD data sits on these three systems", it's the first thing to recheck under issue 4.

**5. Decide whether to certify before a contract makes you.** The highest level in your list is your floor. If the list is empty, MOD's 2026 request still points you at Level 0. Whether to aim higher is a commercial choice, covered in [Chapter 16](16-choosing-the-level.md).

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Assurance register | Every contract and questionnaire, its stated level or profile, its anniversary and its owner | Level decision, Chapter 3, Chapter 12 |
| Level floor | The highest level any current contract needs, with the source for each | Chapter 16, scoping in Chapter 7 |
| SAQ contradictions list | Questions answered differently across contracts, with the true current answer | Evidence pack, Chapter 8 |
| Ring-fence list | Answers that depended on narrow, data-centred scope | Scoping, Chapter 7 |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Assurance register | Every DEFCON 658 contract listed, with level, source and anniversary | "Bids keep a list somewhere" |
| Level floor | One stated level, traced to the contract that requires it | "Level 3, obviously" |
| Old answers | Read side by side; contradictions resolved and the true answer recorded | Copied forward from last year |
| Understanding | You can explain in two sentences what DCC proves and what it doesn't | "We've got DCC, so the product is secure" |

## The trap

The first trap is treating DCC as a bigger SAQ. A team takes last year's answers, pastes them into the new evidence template and waits for the assessor. But the assessor isn't evaluating your answers. They're testing whether they're true, across the whole organisation. An answer that was fine as a self-declaration can fall apart at the first request for evidence.

The second is the certificate as a product claim. Sales hears "certified" and writes "our solution is DCC certified" in the next bid. It isn't. The organisation is. A sharp buyer notices, and now your credibility is the thing under assessment.

The third is assuming the old scope carries across. Under issue 3, a supplier answered for the systems holding MOD data and could, reasonably, leave the rest out. Under issue 4 the question is the organisation's resilience. The ring-fence that made the SAQ manageable is often the first thing an assessor asks about.

## For bid managers

The short version: one certificate now does what a stack of questionnaires used to, and a buyer has to accept it at the right level ([ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf), para 6). That makes the certificate a qualifying fact, not marketing. If you have it, say so plainly, with the level and the date. If you don't, say what level you're working towards and when, because the buyer may accept an improvement plan instead.

Never describe the product as certified. DCC certifies the organisation. Part 3 covers how to write this into a bid.

## A note on frameworks

DCC certifies against one standard: Def Stan 05-138 issue 4. That is the framework of record for this book. MOD publishes a [mapping from issue 4 to other frameworks](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), which helps you reuse ISO/IEC 27001 and Cyber Essentials evidence. NIST SP 800-171 and the CIS Controls appear later as mapped references, never as replacements for 05-138. Map once, comply many.

## Aces High corner

> **Notional example.** Aces High Precision, its contracts, its customers and its horse are entirely fictional. Any resemblance to a real Welsh engineering firm would be a coincidence of the most remarkable kind.

![Line drawing of the Mk 2 Mechanical Pony: a panelled robot horse with a saddle and a "Mk 2" plate, its fetlock joints picked out in orange.](assets/art/pony.svg){ .dcc-spot }

Aces High Precision is a tier-two engineering firm in south Wales, about 80 staff, machining parts for drone and armoured vehicle makers. Its best-known line is a set of titanium fetlock joints for the Army's Mk 2 Mechanical Pony, a carbon-fibre cavalry horse.

Its operations manager, Bethan, starts step 1. She finds six live contracts with DEFCON 658, four SAQs (two contracts sit under one prime who sends its own questionnaire instead), and one email from a prime asking whether Aces High "has DCC yet, and if not, why not".

The register itself is unremarkable. The side-by-side reading is not.

| Question (paraphrased) | SAQ for contract 1 (2023) | SAQ for contract 3 (2024) | SAQ for contract 5 (2025) | True today |
|---|---|---|---|---|
| Multi-factor authentication on all user accounts? | Yes | Yes | Partially | Yes on Google Workspace and the AWS portal. No on the factory network |
| Supported operating systems on all devices? | Yes | Not applicable | Yes | No. Dai, the oldest CNC machine, runs Windows XP |
| Tested backup restore in the last year? | Yes | Yes | Yes | Yes, but for Workspace only. The CNC programs were never included |

Nobody lied, quite. Contract 1's answer was written by someone thinking only about the drawing portal, because that's where the MOD data lived. Contract 3's author decided the factory floor wasn't "IT". Contract 5's author had walked past Dai. Each answer was defensible under the old scope. Put side by side, they describe three different companies.

The finding nobody expected was the backups. Every SAQ said yes, and every SAQ was answering about the email. If ransomware took the factory network, Aces High would have its drawings, its customers' emails and no way to make a single fetlock. Under issue 3 that was arguably out of scope. Under issue 4, which asks whether the business can keep operating, it's the most important gap in the firm.

Dai, for the record, has not been rebooted since 2014. Nobody is entirely sure he would come back. He reappears in [Chapter 7](07-scoping.md).

## Checkpoint

- Do you have one register of every contract and questionnaire that asks about your security, with the level each needs?
- Can you name the contract that sets your level floor?
- Have you read your old SAQ answers side by side and resolved the contradictions?
- Do you know which of those answers relied on a narrow, data-centred scope?
- Can you explain, in two sentences, what DCC proves and what it doesn't?

If yes, you know where you stand and why the ground moved. Next: [translating MOD language](02-translating-mod-language.md) into plain security terms.
