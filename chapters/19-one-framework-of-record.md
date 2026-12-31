> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

> **Part 4 is the author's view.** Facts are sourced and labelled. The recommendations are opinion.

# Chapter 19: One framework of record, or map once, comply many

Count the spreadsheets. There's the ISO/IEC 27001 Statement of Applicability. The Cyber Essentials questionnaire. The 05-138 control register for DCC. A prime's supplier questionnaire, mapped to NIST SP 800-171. Another prime's questionnaire, mapped to something else. Each has an owner, a version history and a slightly different answer to "do you enforce multi-factor authentication?"

Five frameworks, five spreadsheets, one organisation. Nobody planned it. Each customer asked for something, and each time it was quicker to start a new sheet than to work out how the new question related to the old ones.

This chapter argues for one framework of record, with everything else mapped to it once. For a UK defence supplier, I think that has to be Def Stan 05-138 issue 4.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf) | DCC certification at the required level satisfies the 05-138 requirement under DEFCON 658 | Established |
| [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) | No other certification gives direct compliance with the 05-138 controls | Established |
| [MOD mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) (v1) | Maps 05-138 issue 4 to CAF v3.1 (46 controls mapped), NIST SP 800-171 Rev 3 (124), 800-172 (15), NIST CSF 2.0 (105) and 1.1 (99), Cyber Essentials (29), ISO/IEC 27001:2022 (94), ISO 22301 (11) and ISO/IEC 27701 (2). Says organisations "must not assume" a mapped requirement fully satisfies a 05-138 control | Established. Counts are the author's, from the spreadsheet |
| Same | Has no column for CIS Controls. Lists all 148 controls, but numbers Cyber Essentials and CE Plus 1 and 2, where the standard has 0001 and 0002. Marks 2300 as Level 3 only, where the standard has it at Level 1 only | Established, by comparison with [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), Table 1 |

The first two rows are why 05-138 is the obvious record: it's the only framework that's certified for defence, and the MOD has already mapped it to most of the others. The last row is why the record has to be the standard itself, not a convenient spreadsheet about it.

## Think of it like this

You speak English at home. You also get by in French, German and a bit of Welsh. When a French customer writes, you don't keep a separate diary in French. You keep one diary, and translate when you need to.

The framework of record is the language you think in. Everything else is a translation, done once and kept handy.

## Why 05-138, and not something else

I've heard the case for each of the alternatives. Here's how I see them.

| Candidate | Case for | Why I wouldn't make it the record |
|---|---|---|
| Def Stan 05-138 issue 4 | Certified by DCC; required by DEFCON 658; already mapped by the MOD to nine other frameworks | None, for a defence supplier |
| ISO/IEC 27001 | Familiar, international, management-system based | Certificates are scoped to whatever you chose; its controls (Annex A) are deliberately high-level; DCC doesn't accept it in place of 05-138 |
| NIST CSF 2.0 | Good organising structure; widely recognised | Outcome-based, no pass mark; nobody certifies against it |
| NIST SP 800-171 | Technical, familiar to US-facing buyers | Scoped to Controlled Unclassified Information and weighted to confidentiality; not required in UK defence unless a contract says so |
| NIST SP 800-53 | Comprehensive | Not designed to be a supplier's record; see [Chapter 20](20-why-we-follow-800-53-says-nothing.md) |
| CIS Controls | Threat-ranked, sized by Implementation Group | Not in the MOD mapping; not required in UK defence |
| NCSC Cyber Assessment Framework | UK, and 05-138 is built on its structure | Outcome-based; designed for essential services, not supplier certification |

The reasoning in the right-hand column is the author's view. The facts in it are sourced elsewhere in this book.

That last row is worth a moment. 05-138 issue 4 is shaped around the CAF's four objectives, and its control IDs follow them ([Chapter 4](04-def-stan-05-138-issue-4.md)). So choosing 05-138 as your record also gives you the CAF's structure, with the technical detail the CAF leaves out.

## The rule: mapped to, never adopted

Once 05-138 is the record, every other framework becomes a mapped reference. That changes how you write about them.

| Don't write | Write instead |
|---|---|
| "We have adopted NIST SP 800-171." | "Our controls are Def Stan 05-138 issue 4, certified through DCC. We map them to NIST SP 800-171 Rev 3 using the MOD's mapping document." |
| "The Contractor shall comply with NIST SP 800-53." | "The Contractor shall meet Def Stan 05-138 issue 4 at Level 2. Where the Authority requires specific NIST SP 800-53 controls, they are listed in Schedule X and mapped to the 05-138 controls they extend." |
| "We follow CIS Controls." | "We use CIS Controls Implementation Group 2 safeguards to implement selected 05-138 controls. Our mapping is available on request." |
| "ISO 27001 certified, so DCC compliant." | "ISO/IEC 27001 certified for [scope]. The MOD mapping aligns 94 of the 05-138 controls with ISO/IEC 27001 Annex A; we evidence each 05-138 control separately for DCC." |

The difference matters because "adopted" is a promise. If you've adopted 800-171, a customer can ask you to evidence all of it. If you've mapped to it, you're saying which of your controls answer which of its requirements, and the gaps are visible.

The "write instead" wording in that table is mine, not the MOD's. Adapt it to your contract.

## What you actually do

```mermaid
flowchart LR
    accDescr: One framework of record. Evidence is held once against a single Def Stan 05-138 issue 4 control register of 148 rows. From that register it maps out to CAF v3.1, NIST SP 800-171 Rev 3, ISO/IEC 27001, Cyber Essentials, CIS Controls (your own mapping) and customer questionnaires.
    R["Def Stan 05-138 issue 4<br/>Control register: 148 rows"] --> M1["CAF v3.1"]
    R --> M2["NIST SP 800-171 Rev 3"]
    R --> M3["ISO/IEC 27001"]
    R --> M4["Cyber Essentials"]
    R --> M5["CIS Controls<br/>(your own mapping)"]
    R --> M6["Customer questionnaires"]
    E["Evidence, held once"] --> R
```

1. **Build one register from the standard.** One row per 05-138 control, 148 rows, with the levels taken from the standard's Table 1, not from any spreadsheet about it. Owner, evidence and status go on the row.

2. **Add each other framework as columns.** Import the MOD mapping's columns for CAF, 800-171, CSF, Cyber Essentials and ISO. Then reconcile: count controls per level and check you get 3, 101, 139 and 144. If not, find out why before you trust anything else.

3. **Map anything else yourself, once.** The MOD mapping has no CIS column. If you use CIS Controls, add your own mapping and label it as yours. The same goes for any customer-specific framework.

4. **Hold evidence once, against the 05-138 row.** When a customer asks a question in another framework's language, find its column, look along the row, and point to the same evidence.

5. **Answer questionnaires from the register.** Each customer questionnaire becomes a view of the register, not a new spreadsheet. The answer to "do you enforce MFA?" is the same everywhere, because it comes from one row.

6. **Watch for scope.** A mapping says two requirements are about the same thing. It doesn't say your evidence for one covers the scope of the other. Your ISO certificate may cover the drawing portal; your 05-138 scope covers the business. The MOD's own mapping warns about exactly this.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Control register | 148 rows of 05-138, levels from the standard, with owner, evidence and status | DCC, every questionnaire |
| Mapping columns | One per framework, sourced and dated | Customer questions, bids |
| Own-mapping notes | For frameworks the MOD doesn't map, such as CIS Controls | Transparency with customers |
| Reconciliation check | Per-level counts against the standard | Confidence in the register |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Record | One register, from the standard | One spreadsheet per framework |
| Mappings | Columns on the register, sourced | Separate sheets with their own answers |
| Wording | "Mapped to" | "Adopted" |
| Evidence | Held once, referenced many times | Collected afresh for each questionnaire |
| Checks | Per-level counts reconcile | Imported and trusted |

## The trap

The first trap is the convenient spreadsheet. The mapping document is easier to filter than the PDF, so people build their register from it. It's a good mapping, but it isn't the standard. It has one control at the wrong level, and two IDs written differently, which is enough to lose them if you join on the ID.

The second is adopting by accident. A bid says "we follow NIST". A contract incorporates the bid. Now you've arguably adopted something you never mapped ([Chapter 13](13-the-hierarchy-of-requirements.md)).

The third is mapping as proof. A tick in the ISO column doesn't mean your ISO evidence satisfies the 05-138 control. It means they're about related things. The MOD says so; believe it.

## For bid managers

When a customer asks about a framework you aren't certified against, don't say you've adopted it. Say what you're certified against, and that you map to theirs. Offer the mapping. That's more honest and, in my experience, scores better: it shows you know the difference.

## A note on frameworks

This chapter is the note on frameworks, and the house rule is the summary: map once, comply many. One record, 05-138 issue 4. Every other framework a column on the same row.

## Aces High corner

> **Notional example.** Aces High Precision and its spreadsheets are fictional. The spreadsheets have asked to be described as "legacy" rather than "fictional".

Aces High has the five spreadsheets from the opening, plus a sixth, for a US-owned prime that asked about NIST SP 800-171. Rhys, the IT manager, maintains three. Bethan, the operations manager, maintains two. Nobody's quite sure who maintains the sixth.

After the Mk 3 bid work ([Chapter 15](15-measurable-not-bland.md)), Gethin, the bid manager, asks for one place to answer customer questions from. Rhys decides to merge everything into the DCC control register, which already has 144 rows for Level 3, each with an owner. He'll import the MOD mapping's columns so that every question can be answered by looking along a row.

He imports the mapping by control ID. Then, because Bethan has made reconciliation a habit, he counts controls per level in the merged sheet, using the level flags from the mapping. He gets 99, 137 and 143. The register says 101, 139 and 144.

It takes him an hour to find why. Two of the rows never arrived. The register has Cyber Essentials and CE Plus as 0001 and 0002. The mapping has them as 1 and 2, so when he matched on control ID they matched nothing and dropped out without a word. Cyber Essentials applies from Level 0 and CE Plus from Level 2, so that's one missing at Level 1 and two at Levels 2 and 3. And the mapping marks 2300, the data security principle, as Level 3 only. The standard has it at Level 1 only. That's a second one missing at Level 1, and one extra at Level 3.

The finding nobody expected was which two rows had gone. Out of 148, the merge had quietly dropped the two certificates that DCC depends on ([Chapter 12](12-keeping-it.md)), for want of some zeros. The wrong level was the MOD's slip. The missing rows were Aces High's own, and without the count nobody would have noticed either.

Rhys keeps the levels from the standard, the mapping columns from the mapping, and a note on the register explaining the three differences. Control IDs are now stored as text. Five of the six old spreadsheets are archived. The sixth, it turns out, belonged to a contract that ended in 2023.

## Checkpoint

- Do you have one control register, built from 05-138 issue 4 itself?
- Are other frameworks columns on that register, not separate spreadsheets?
- Do your per-level counts reconcile to 3, 101, 139 and 144?
- Do you say "mapped to", never "adopted", in bids and contracts?
- Is your own mapping for CIS Controls, if you use them, labelled as yours?

If yes, you think in one framework and translate the rest. Next: [why "we follow 800-53" says nothing](20-why-we-follow-800-53-says-nothing.md).
