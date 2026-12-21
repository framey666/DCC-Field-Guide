> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 8: Building the evidence pack, or say it, do it, show it

There is a folder. It's called "DCC Evidence", and it has 312 files in it. Some are policies. Some are screenshots called "Screenshot 2026-03-14 at 10.42.17". One is a 94-page information security manual that someone has helpfully attached to every single control. Nobody is quite sure which screenshot proves what, but there are a lot of them, and that feels reassuring.

It isn't. An assessor doesn't weigh evidence. They read it, one question at a time, looking for the sentence or the setting that shows the control is met, in scope, now. If they can't find it, IASME's guidance lets them mark the question failed. Volume doesn't help. Precision does.

This chapter is about building an evidence pack that an assessor can mark quickly and that you can keep current without starting again every year.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clause 2.4 | Each control needs "a documented and implemented control in place with auditable evidence" | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 2.5 | Maintaining that documentation is also a requirement for ongoing DCC certification | Established |
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) (v2.2) | The Assessment Submission Record (ASR) holds your answers. Restating the guide's example isn't enough; add context on how each control is met. Evidence must be relevant and point to the exact section. If the assessor can't find it, they may ask or mark the question failed | Established |
| Same | Every question has an "Expected Evidence" note. Questions are drawn from the MOD SAQ where possible, and carry the SAQ question ID | Established |
| Same | You host the evidence. The final archive is hashed (SHA-256). No changes after submission unless the assessor asks. Keep everything, unchanged, for three and a half years. Copy the ASR to start the next one; never edit the original | Established |
| Same, "Assessor Judgement" | Assessors judge whether your approach is proportionate and adequate, and can add or remove a point. A policy with no evidence it's followed can drop to not met | Established |

The ASR is a structured document. For each control you get the requirement, some plain-English explanation (the "Jargon Buster"), then one or more questions. Each question has fixed answer options, an example answer, and the expected evidence. Your job is to choose the answer, explain how it's true, and point to the proof.

## Think of it like this

A tax return with receipts. The form asks a question; you write a number. The inspector doesn't want a box of every receipt you've ever kept. They want the receipt that supports that number, dated in the right tax year, with the line highlighted. If they have to dig, they start wondering what else is in the box.

The ASR is the return. The evidence is the receipts. The hash is you sealing the envelope.

## Say it, do it, show it

Most controls need three kinds of proof, and assessors look for all three.

| Kind | What it proves | Typical evidence | Weak version |
|---|---|---|---|
| Say it | You've decided what should happen | Policy, standard, procedure, with the relevant section cited | A policy that exists but covers a different scope, or nobody has read |
| Do it | It happens, repeatedly | Records: tickets, logs, reports, meeting minutes, training records, samples over time | One example from the week before the assessment |
| Show it | It's working now | Configuration, console views, live demonstration in the practical phase | A screenshot with no date, no system name and no context |

A control with only "say it" evidence is the commonest weak answer. IASME's guide uses exactly this example: if a control asks whether a policy exists and whether it's followed, and there's no evidence it's followed, the assessor may score the control not met rather than partially met. At Levels 1 and 2 a not met fails the objective. At Level 3 anything less than fully met fails the level.

## What good evidence looks like

Every piece of evidence should pass five checks. They're the author's distillation of IASME's guidance and what assessors tend to ask, not an official list.

| Check | Question | Fails when |
|---|---|---|
| Specific | Does it point at the exact section, setting or record? | "See Information Security Manual" |
| In scope | Does it cover the whole DCC scope, or say which part? | A screenshot of the office network for a control that applies to the factory too |
| Current | Is it dated inside the period it claims to cover? | A penetration test report from 2023 |
| Repeated | Does it show the control operating over time, not once? | One patching report |
| Owned | Is there a named person who can explain it on the day? | Nobody knows who took the screenshot |

Two of those deserve a word.

Specific matters because the assessor is reading hundreds of questions. IASME's guide says that if a long policy supports several controls, you must reference the exact section for each answer. Cite "Access Control Policy v3.2, section 4.3, paragraphs 2 to 4", not "Access Control Policy".

In scope matters because scope is where issue 4 differs from issue 3. If your evidence for patching covers the laptops and not the factory PCs, say so, and either add the factory evidence or explain the compensating control. An assessor who notices the gap before you mention it will start sampling harder.

## What gets marked down

| Pattern | Why it hurts |
|---|---|
| Restating the example answer | The guide says context "can be the determining factor". A copied example says nothing about you |
| One big document for everything | The assessor can't find the part that applies, and may mark it failed |
| Policy with no records | Can drop from partial to not met |
| Evidence covering part of the scope, unstated | Looks like under-scoping, invites wider sampling |
| Evidence created for the assessment | Records dated last week for an annual process look like what they are |
| Undated, unlabelled screenshots | Can't be tied to a system, a scope or a time |
| Changing files after submission | Breaks the hash; unauthorised changes can fail the whole assessment |

## Building the pack

```mermaid
flowchart LR
    accDescr: Building the evidence pack, left to right. The control register and the scope inventory feed an evidence index with one row per question. Collect say, do and show evidence per question and scope area, apply five checks (specific, in scope, current, repeated, owned), write the ASR answers with context and section references, then archive, hash and keep for 3.5 years. A refresh calendar loops back from the index to collection.
    REG["Control register<br/>(Chapter 4)"] --> IDX["Evidence index<br/>one row per question"]
    SCOPE["Scope inventory<br/>(Chapter 7)"] --> IDX
    IDX --> COL["Collect: say, do, show<br/>per question, per scope area"]
    COL --> CHK["Five checks:<br/>specific, in scope, current,<br/>repeated, owned"]
    CHK --> ASR["Write ASR answers<br/>with context and<br/>section references"]
    ASR --> ARC["Archive, hash,<br/>retain 3.5 years"]
    IDX -. "refresh calendar" .-> COL
```

**1. Build an evidence index, not a folder.** One row per ASR question: control ID, question ID, the answer you'll give, the evidence file, the section or setting it points to, which part of the scope it covers, the owner, the date, and when it next needs refreshing. The folder holds files. The index holds meaning.

**2. Start from "Expected Evidence".** Each question in the Applicant Guide lists what the assessor will want. Use it as your first draft of the evidence column. Then add what you actually have.

**3. Collect by owner, not by control.** Give each principle owner ([Chapter 4](04-def-stan-05-138-issue-4.md)) their rows and a deadline. People find evidence faster in their own systems.

**4. Collect "do it" evidence over a period.** Three months of patch reports, four quarters of access reviews, a year of training records. Start collecting before you think you need to.

**5. Run the five checks on every row.** Anything that fails gets fixed or replaced before it goes near the ASR.

**6. Write the answers last.** With the evidence in hand, answer each question in your own words: what you do, where, who does it, how often, and where the proof is, with the section reference.

**7. Label every screenshot.** System name, scope area, date, and what it shows, in the filename or on the image. Your future self, on assessment day, will be grateful.

**8. Freeze, archive and hash.** When you submit, put everything in one archive, record the SHA-256 hash with your assessor, and move the archive to storage that nothing will tidy away ([Chapter 6](06-who-assesses-you.md)).

## Keeping it current

The pack shouldn't be rebuilt for every attestation. Build it once, then keep it alive.

The evidence index becomes the master. Each row has a refresh date. Policies refresh annually, patch and vulnerability reports monthly or quarterly, access reviews at whatever cadence you've committed to, penetration tests on the cycle 2403 requires. A simple calendar, owned by one person, tells each owner what's due.

House rule: spreadsheets are outputs, not masters. The index can live in a spreadsheet for a small firm, but the evidence lives in the systems that produce it, and the index points there. If the spreadsheet is the only place a fact exists, it isn't evidence.

At the next assessment, IASME recommends copying the frozen ASR and editing the copy. The original stays sealed, matching its hash. The copy, updated from a living index, takes weeks rather than months.

## Map once, comply many

Key the index to Def Stan 05-138 control IDs, then add columns for any other framework you answer to: Cyber Essentials, ISO/IEC 27001, a prime's own questionnaire. When a prime sends its questionnaire, you answer it from the index, pointing to the same evidence. That's the practical meaning of the house rule, and it's where an evidence pack starts paying for itself outside DCC.

> **Myth: "More evidence is safer."** More evidence is slower to mark and easier to contradict. One well-labelled record that answers the question beats ten that nearly do. Every extra file is another thing that might be out of date or out of scope.

## When the contract still says issue 3

Some suppliers are still delivering under a contract that names an issue 3 Cyber Risk Profile, Very Low to High, and nothing newer has come through. (If you want the refresher on how the Cyber Security Model sets requirements, [Secure by Design, Chapter 5](https://framey666.github.io/sbd-minus-smoke-and-mirrors/manual/05-supply-chain/) covers it.) MOD's position is plain: suppliers "should continue to comply with existing contractual obligations", and any change will come "through established procurement, commercial or contract-management processes" ([CSM guidance](https://www.gov.uk/guidance/cyber-security-model), 10 December 2026). Established. The issue 3 obligation stands until someone changes it.

That doesn't mean running two programmes. The approach in this book holds. What changes is what you map to and what you hand over.

| Layer | Contract names an issue 4 level | Contract still names an issue 3 profile |
|---|---|---|
| Framework of record | 05-138 issue 4, at your level | Still issue 4, as the target. The issue 3 profile becomes a second column you map to, because it's what the contract binds you to |
| Middle layer ([Chapter 22](22-building-the-canonical-technical-control-set.md)) | 800-171 or CIS Controls | Unchanged |
| Build and evidence | One evidence index keyed to issue 4 IDs | The same index, the same evidence |
| Output | DCC certificate and a CSM v4 response | Whatever the contract asks for against the issue 3 profile, plus a DCC readiness view kept ready for the next amendment, anniversary or bid |

The table is the author's view. The reasoning is simple: the evidence is the expensive part, and it doesn't care which issue it's mapped to. The whole choice, issue 3 branch included, is drawn as a flowchart in [Chapter 22](22-building-the-canonical-technical-control-set.md#the-whole-decision-in-one-picture).

Keep issue 4 as the record for two reasons. Every new Risk Assessment and every anniversary review is heading there ([ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf), paras 7 to 10, established). And issue 4's scope is wider. Issue 3 in practice looked at the systems holding MOD Identifiable Information; issue 4 looks at business-critical operations across the legal entity ([Chapter 5](05-issue-3-to-issue-4.md)). Evidence built for the wider scope usually covers the narrower one. The reverse isn't true. (Author's view.)

The extra work is the issue 3 column. MOD's mapping document covers issue 4 only, and there's no official issue 3 to issue 4 table ([Chapter 5](05-issue-3-to-issue-4.md)), so you build it yourself, against the profile your contract names. Most issue 3 rows should land on an issue 4 control you already evidence. A few won't: anything written specifically about handling MOD Identifiable Information, which issue 4 no longer references, needs its own row and its own evidence. Assumption: a few days' work for an index the size of Level 2, done once and then maintained.

Three things to know before you settle in.

**1. Don't wait for the change.** ISN 2025/07 says suppliers on existing contracts will be told their v4 level and RAR before the contract anniversary (para 9), asks suppliers to comply with the latest issue of 05-138 (para 10), and tells you to ask your delivery team or buyer if you want an updated Risk Assessment sooner (para 11). Established. That a stuck contract moves only at amendment, renewal or anniversary is an assumption: it depends on how your contract cites 05-138. If the anniversary has passed with no v4 RAR, ask.

**2. A DCC certificate may not discharge an issue 3 obligation.** [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf) tells buyers to accept DCC at an equal or higher level against 05-138 "Issue 4, onwards" (paras 5 and 6), and its table maps DCC levels to issue 4 levels only (para 7). Whether a certificate satisfies an issue 3 profile is not established. Offer it anyway, alongside the request for a v4 RAR, and get the buyer's answer in writing.

**3. Tell one story.** The issue 3 response and your DCC scope attestation describe the same business. If they disagree, the signed attestation wins and the other looks careless, or worse. In practice the issue 3 response is now often a prime's own questionnaire, because MOD's tool runs on CSM v4 (assumption). [Chapter 14](14-issue-3-versus-issue-4-in-a-bid.md) tells the bid-side version of this story.

> **Myth: "We're on issue 3, so issue 4 can wait until the contract changes."** It can wait until the anniversary review, the next bid or the prime's next questionnaire. Then you start a level-sized gap with a deadline attached. Building to issue 4 now and mapping back to issue 3 costs one extra column.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Evidence index | One row per ASR question, with evidence, section, scope, owner, date, refresh | ASR, attestation, other questionnaires |
| Evidence repository | The files, labelled, in storage you control | ASR, archive |
| Assessment Submission Record | Your answers with context and references | Theoretical and practical scoring |
| Refresh calendar | What's due, when, and who owns it | Chapter 12 |
| Issue 3 column (only if a contract still names issue 3) | Your own crosswalk from the contract's issue 3 profile to the issue 4 index | The contract's issue 3 response, the request for a v4 RAR |
| Sealed archive and hash | The frozen submission | Moderation, attestation, recertification |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Structure | Index by question, files labelled, sections cited | A folder of 312 files |
| Coverage | Say, do and show for each control that needs them | Policies only |
| Scope | Each piece of evidence says which part of the scope it covers | Office evidence presented for the whole firm |
| Currency | Do-it evidence over at least one cycle, dated | One example from last week |
| Ownership | A named owner for every row, who can explain it | "Rhys took most of the screenshots" |
| Afterwards | Archive sealed; index kept as a living document | Folder renamed "DCC Evidence OLD" |

## The trap

The first trap is the manual for everything. A firm with a well-written information security manual cites it for 90 controls. The assessor opens it 90 times, can't find the relevant part for half of them, and raises clarification after clarification. The theoretical phase runs out of agreed rounds. Cite sections, every time.

The second is the policy that was written for something else. Policies drafted for an ISO/IEC 27001 certificate or a customer audit often carry that scope in their first paragraph: "This policy applies to the customer portal". The text is fine. The scope statement quietly tells the assessor the control doesn't cover the rest of the business. Read the first page of every policy you cite.

The third is the evidence sprint. Records for quarterly processes are produced in the fortnight before submission: four access reviews, all dated in the same week. Assessors notice, and it changes how they read everything else. If a process hasn't been running, say so, show when it started and what it's found, and score it honestly. A credible partial beats an implausible full.

## For bid managers

The evidence pack is also your bid library. If your security lead has built an index keyed to Def Stan 05-138, every security question in a tender can be answered from it, with evidence a buyer can check. That's the difference between "we take security seriously" and "here's our certificate, our scope and the record that shows it". [Chapter 15](15-measurable-not-bland.md) and [Example E](27-example-e-the-winning-bid.md) build on this.

## A note on frameworks

Def Stan 05-138 issue 4 is the framework of record, and the ASR is structured by its control IDs. MOD's mapping document lets you add ISO/IEC 27001, Cyber Essentials, NIST SP 800-171 and other columns to your index, so the same evidence serves several masters. The CIS Controls aren't in MOD's mapping, but you can add your own column if you use them. Either way, key everything to the 05-138 ID first and let the other frameworks hang off it. Map once, comply many.

## Aces High corner

> **Notional example.** Aces High Precision and its paperwork are fictional. Any resemblance to a real policy library would be unremarkable, which is rather the point.

Aces High has 31 policies, most written three years ago for the ISO/IEC 27001 certificate on the drawing portal. Bethan starts the evidence index and does what this chapter says: she reads the first page of each one.

Nineteen of them open with the same sentence: "This policy applies to the provision of the customer drawing portal." The access control policy, the patching policy, the backup policy and the incident response policy are all, by their own wording, about one system. The text inside them is perfectly good. But cited as-is, they'd tell the assessor that Aces High's access control covers the portal and nothing else. Bethan rewrites nineteen first paragraphs, has the managing director approve them, and starts the "do it" clock from that date.

The second finding came from a screenshot. Rhys pulls the device management console to evidence patching: 64 devices enrolled, 64 compliant, 100 per cent. It's a lovely screenshot. Bethan checks it against the scope inventory from [Chapter 7](07-scoping.md). Aces High has 80 staff, most of whom have a laptop, plus shared PCs in the factory, the quality lab and despatch. The inventory lists 91 devices that should be managed. The console has 64.

The gap is 27 machines: the shop-floor PCs, the quality lab PC, two despatch terminals, the PC that used to load Dai, and a laptop belonging to someone who left in 2025 and still turns up in the sign-in logs once a month. None of them is enrolled. None of them was ever in the Cyber Essentials Plus scope. Every one of them is in the DCC scope.

The evidence was accurate. It just answered a smaller question than the one being asked. Rhys spends the next fortnight enrolling what can be enrolled and listing what can't, with reasons. The leaver's laptop is retrieved from a drawer in the leaver's new employer's office, which is a story for another day.

## Checkpoint

- Do you have an evidence index with one row per ASR question, rather than a folder?
- Does every piece of evidence pass the five checks: specific, in scope, current, repeated, owned?
- Do your policies' scope statements match your DCC scope?
- Have you been collecting "do it" evidence for at least one cycle?
- Is there a refresh calendar, with an owner, so the pack stays current?
- Do you know where the sealed archive will live for three and a half years?
- If any contract still names an issue 3 profile, is it a column in your index, and have you asked for a v4 RAR?

If yes, your evidence will survive contact with an assessor. Next: [assessment day](09-assessment-day.md).
