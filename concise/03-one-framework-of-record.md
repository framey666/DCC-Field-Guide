> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 3: One framework of record, or map once, comply many

Count the spreadsheets. The ISO/IEC 27001 Statement of Applicability. The Cyber Essentials questionnaire. The DCC control register. One prime's questionnaire mapped to NIST, and another's mapped to something else. Each has its own owner, its own version history and a slightly different answer to "do you enforce multi-factor authentication?"

Nobody planned it. Each customer asked for something, and each time it was quicker to start a new sheet than to work out how the new question related to the old ones.

You speak English at home and get by in French and a bit of Welsh. When a French customer writes, you don't start a second diary in French. You keep one diary, and translate when you need to. The framework of record is the language you think in.

## Why it has to be 05-138

For a UK defence supplier I don't think this is close. 05-138 issue 4 is what DEFCON 658 requires and what DCC certifies. IASME says [no other certification](https://iasme.co.uk/defence-cyber-certification/?p=89) gives direct compliance with it. And the MOD has [already mapped it](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) to most of the others. (All established.)

| The alternative | Why I wouldn't make it the record |
|---|---|
| ISO/IEC 27001 | Certified for whatever scope you chose. DCC doesn't accept it in place of 05-138 |
| NIST CSF 2.0 | A good way to organise. No pass mark |
| NIST SP 800-171 | Scoped to one type of US government information, and weighted to confidentiality |
| NIST SP 800-53 | A catalogue. Chapter 7 is about this one |
| CIS Controls | Well ranked and practical, but nothing in UK defence requires it |
| NCSC Cyber Assessment Framework | Built for essential services, and nobody certifies suppliers against it. 05-138 already has its shape |

Several of those are good. Two of them come back in the next chapter with a job to do. The job just isn't this one.

## Mapped to, never adopted

Once 05-138 is the record, every other framework becomes a column beside it. That changes one word in your contracts and bids, and the word matters.

"Adopted" is a promise. If you've adopted 800-171, a customer can ask you to evidence all of it. "Mapped to" says which of your controls answer which of its requirements, and it leaves the gaps where everyone can see them.

| Don't write | Write instead |
|---|---|
| "We have adopted NIST SP 800-171." | "Our controls are Def Stan 05-138 issue 4, certified through DCC. We map them to NIST SP 800-171 Rev 3 using the MOD's mapping document." |
| "We follow CIS Controls." | "We use CIS Controls safeguards to implement selected 05-138 controls. Our mapping is available on request." |
| "ISO 27001 certified, so DCC compliant." | "ISO/IEC 27001 certified for [scope]. We evidence each 05-138 control separately for DCC." |

(My wording, not the MOD's. Fit it to your contract.)

## How to build it

**One register, from the standard itself.** One row per control, with the levels taken from Table 1. The control ID is the key that everything else hangs from, so store it as text.

**Other frameworks are columns.** Import the MOD's mapping for 800-171, ISO, Cyber Essentials and the rest. There's no CIS column in it, so if you use CIS Controls, you map them yourself and label the mapping as yours.

**Count before you trust.** You should get 3, 101, 139 and 144 controls at Levels 0 to 3. Build from the mapping spreadsheet instead of the standard and you won't, for two reasons. It has control 2300 at Level 3 only, where the standard has it at Level 1 only. And its first two rows, Cyber Essentials and Cyber Essentials Plus, are numbered 1 and 2 rather than 0001 and 0002, so if you join on the control ID they quietly disappear. (Established, by comparing the two documents.) It's a good mapping. It isn't the standard.

**Hold evidence once.** When a question arrives in somebody else's framework, find the column, look along the row, and point at the same evidence. The answer about multi-factor authentication is now the same everywhere, because there's only one of it.

**Watch the scope.** A mapping says two requirements are about the same thing. It doesn't say your evidence for one covers the other. Your ISO certificate may cover the customer portal while DCC covers the factory. The MOD's own document warns you not to assume, and it's right.

**More in the full book:** [one framework of record](https://framey666.github.io/DCC-Field-Guide/19-one-framework-of-record/), and [contracts that still name issue 3](https://framey666.github.io/DCC-Field-Guide/08-building-the-evidence-pack/).
