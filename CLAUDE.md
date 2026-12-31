# CLAUDE.md: DCC field guide

A field guide to getting and keeping Defence Cyber Certification (DCC), written from the supplier side. It follows Secure by Design's shape: theory, practice, worked examples. Published on GitHub Pages from this repo.

## Readers
- Primary: supplier security leads. Peer to peer, control level, no basics.
- Secondary: bid managers, through Part 3, which must make sense on its own.

## Baseline
- Def Stan 05-138 issue 4 and Cyber Security Model v4. Issue 3 appears only as legacy.
- One framework of record: 05-138 issue 4. NIST SP 800-171 and CIS are mapped references, never "adopted".
- The NIST 800-171 versus CIS Controls choice for the middle layer is still open. Do not settle it in a chapter without the author.

## Hard rules
- No employer material: no technology choices, team structures, operating model, documents or client names.
- Worked examples use the fictional Aces High Precision only. Welsh tier-two engineering firm, about 80 staff. Google Workspace, AWS customer drawing portal, legacy CNC factory network. Aims for Level 3, lands Level 2, then closes the gap. Later acquired by a rail-and-confectionery group that supplies shared HR, payroll, finance, service desk and possibly identity.
- Public sources only: ISNs, Def Stan text, IASME, gov.uk. Cite by name and link.
- Label key claims as established, assumption or author's view.
- Part 4 (frameworks) is the author's opinion and must read as such.

## Overlap with Secure by Design
Secure by Design, Minus the Smoke and Mirrors (github.com/framey666/sbd-minus-smoke-and-mirrors) already covers, in Chapter 5: organisational versus capability assurance, the SAQ and CSM v4, how the level is set, the 05-138 Issue 4 level table (3 / 101 / 139 / 144 controls), and a vague-to-measurable requirements table. Link to it and build on it. Do not rewrite it.

## Voice (taken from Secure by Design)
Read STYLE.md before drafting any chapter.

## Chapter shape in this book
STYLE.md gives the series shape. To keep this book shorter, it departs from it in three places:
- One closing section, "Checkpoint": a Good enough | Not yet table, then "If the middle column describes you, ... Next: ...". No separate "Good enough looks like" and no yes/no list.
- No "What you produce" section. Artefacts go in `chapters/30-appendix-artefacts.md`, with a one-line link from the chapter.
- "A note on frameworks" appears in Part 4 only.
MOD terms are defined in the glossary, not in Chapter 2.

## Layout
- `outline.md`: current outline and open questions.
- `chapters/NN-slug.md`: one file per chapter.
- `concise/`: the concise edition, a separate short e-book on carrying a control from 05-138 and the CAF down to a setting. Not part of the website.
- Diagrams as Mermaid inside the chapter file.
