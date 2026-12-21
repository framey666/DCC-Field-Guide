> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 12: Keeping it, or the certificate is the easy bit

The certificate arrives by email. Someone prints it. Someone else frames it, and it goes on the wall in reception next to the ISO certificate and a photograph of the managing director shaking hands with a junior minister. The project team has a curry. The project closes.

Eleven months later, nobody can remember who signed the scope attestation, the person who ran the backup tests has left, the Cyber Essentials Plus renewal went to whoever was cheapest, and an email arrives asking for the annual attestation. It needs signing by Friday.

DCC is assessed at a point in time and certified for three years. The gap between those two facts is where certification is lost.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [DCC Process Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Process-Guide.pdf) (v1.4) | Certification is valid for three years. Annual attestation at the end of years 1 and 2. It expires at the end of year 3, and you reapply | Established |
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) v2.2, "Maintaining Certification" | You must stay compliant with the controls throughout. You must maintain Cyber Essentials at all levels and Cyber Essentials Plus at Levels 2 and 3. Minor operational changes needn't be reported; significant changes must be discussed with your CB to decide whether recertification is needed. The annual attestation confirms scope hasn't changed significantly. Failure "may result in the loss of certification" | Established |
| Same, evidence retention | Keep all assessment documents unchanged for at least three and a half years, available to IASME or MOD on request. To reuse your submission for renewal or uplift, edit a copy, never the original | Established |
| [DCC Scoping Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Scoping-Guidance.pdf) (v1.3) | Scope should be the same at every level and is reviewed at renewal or when levels change. Changes, such as restructuring, must be communicated and justified. The signed scope attestation warns that misleading, inaccurate or incomplete statements may lead to invalidation and revocation | Established |
| [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf), para 5 | Buyers accept DCC from suppliers "holding and maintaining current, valid" certification at the right level | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A paras 1.5 and 2.3 | Certification covers the single legal entity assessed. A supplier with contracts at different levels certifies at the highest | Established |

Notice what isn't there: a definition of "significant change". IASME leaves that to you and your CB. That's sensible, because every business is different, and dangerous, because it means the decision gets made by whoever happens to notice.

## Think of it like this

An MOT certificate says the car was roadworthy on the day it was tested. It doesn't say the brakes still work in month eleven. If you fit a bigger engine, lower the suspension and take the back seats out, the certificate is still in the glovebox, and your insurer will still be very interested in what you didn't tell them.

DCC is the MOT, the insurance declaration and the logbook in one. The annual attestation is you telling the insurer nothing has changed. Make sure that's true before you sign it.

## What breaks a certificate

Certification is rarely lost to a dramatic breach. It drifts away in small, reasonable decisions taken by people who didn't know they were touching it.

| What happens | Why it matters | Usually caught by |
|---|---|---|
| Cyber Essentials or CE+ lapses, or renews with a different scope | Maintaining CE (and CE+ at Levels 2 and 3) is a condition of DCC, and CE scope must still cover the DCC scope | Nobody, until the attestation |
| A new site, line or OT segment | Scope has changed. The Scoping Guide expects it justified | The facilities team, who don't know DCC exists |
| A function moves to a third party or a parent | Controls you evidenced yourself are now someone else's, and must still be shown as met | The finance director's cost review |
| A legal-entity change: acquisition, merger, restructure | Certification covers one legal entity. A new owner can change what's in scope overnight | Lawyers, who are thinking about other things |
| A key service is cancelled or downgraded | Monitoring, backups or MDM no longer do what the evidence said | Procurement's renewal calendar |
| The person who owned a control leaves | The control still exists; the knowledge of how to operate it doesn't | The next incident |
| A new contract at a higher level | ISN 2026/01 says certify at the highest level you need | The bid team, at award |

Every row in that table is a normal business event. That's the point. Keeping DCC is mostly about connecting normal business events to someone who knows what they mean.

## What you actually do

```mermaid
flowchart LR
    accDescr: The three-year certificate cycle. After issue, run controls as business as usual. Minor changes need nothing; significant changes are discussed with the Certification Body first, which decides whether to record the decision or reassess. A pre-attestation check in months 10 to 11 leads to the annual attestation at the end of years 1 and 2. The renewal assessment starts at month 30, so a new certificate is in place before year 3 ends.
    A["Certificate issued<br/>Year 0"] --> B["Run controls<br/>as business as usual"]
    B --> C{"Change<br/>proposed?"}
    C -- "Minor" --> B
    C -- "Significant" --> D["Discuss with CB<br/>before it happens"]
    D --> E{"Recertification<br/>needed?"}
    E -- No --> F["Record decision<br/>and rationale"]
    E -- Yes --> G["Reassess<br/>(scope or level)"]
    F --> B
    G --> B
    B --> H["Pre-attestation check<br/>Months 10 to 11"]
    H --> I["Annual attestation<br/>End of years 1 and 2"]
    I --> B
    B --> J["Renewal assessment<br/>Start month 30"]
    J --> K["New certificate<br/>before year 3 ends"]
```

1. **Hand the controls to their owners, properly.** At the end of the project, each principal owner from [Chapter 8](08-building-the-evidence-pack.md) gets their controls as part of their job description, with the evidence they're expected to produce and how often. If the project team owns them, they'll stop when the project stops.

2. **Write down what "significant" means for you.** IASME doesn't define it, so agree a list with your CB in year one. In my view it should include at least: a new site or OT segment, any change of legal entity or ownership, moving an in-scope function to a third party or parent, losing or rescoping CE or CE+, and stopping or materially changing any service your evidence relies on. (Author's view. Your CB may want more.)

3. **Wire the list into change control.** Add one question to your change process and your procurement and legal checklists: "Does this touch DCC scope or a DCC control?" The people who move a payroll contract or sign a lease won't read 05-138, but they will answer one question.

4. **Talk to your CB before, not after.** The Applicant Guide says significant changes must be discussed with your CB to decide whether recertification is needed. Do it while the change is still a plan. Record the discussion and the outcome. If the CB says no recertification, that note is your evidence when someone asks later.

5. **Run your own check before each attestation.** Two months before the anniversary, rerun the scope lenses from [Chapter 7](07-scoping.md) against what's actually there, check CE and CE+ are current with the right scope, sample each objective's evidence for currency, and check every owner is still employed and still knows they're an owner. Only then sign.

6. **Keep the original pack untouched.** The submission, evidence and hash are retained unchanged for three and a half years, longer than the certificate lasts. For renewal or uplift, copy the submission and edit the copy. Assessors will compare.

7. **Start renewal at month 30.** A full assessment takes months, and the certificate must be current for buyers to accept it. Aim to have the new certificate before the old one expires, not to start the process then. Let your bid team know the dates.

8. **Treat uplift as renewal, early.** If you need a higher level, whether for a new contract or because you missed it first time, the scope should stay the same and the assessment covers the gap. Plan it the same way as renewal, just sooner.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Control ownership register | Every control, its owner, the evidence they produce and how often | Business as usual, attestation |
| Significant change criteria | Your agreed list of what counts, and who decides | Change control, procurement, legal |
| CB change log | Each discussion with your CB, the outcome and rationale | Attestation, renewal |
| Pre-attestation check | Dated record of the scope rerun, CE and CE+ check and evidence sample | The attestation itself |
| Certification calendar | DCC, CE, CE+ and key service renewal dates in one place | Bid team, procurement |
| Sealed original pack | The assessed submission, evidence and hash, untouched | IASME or MOD moderation, renewal |

The certification calendar is the cheapest thing on that list and the one most often missing. DCC depends on at least two other certificates with different renewal cycles, and on several service contracts. If their dates live in different people's diaries, one of them will lapse.

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Ownership | Controls in job descriptions | Controls in a project plan that's closed |
| Change | One DCC question in change, procurement and legal checklists | "Security will hear about it eventually" |
| Significant change | Written criteria agreed with the CB | Decided case by case, after the fact |
| Attestation | Signed after a dated check | Signed because it's Friday |
| CE and CE+ | Renewed early, scope checked against DCC | Renewed by whoever was cheapest |
| Renewal | Started at month 30 | Started when the reminder email arrives |

## The trap

The first trap is closing the project. Certification feels like the finish line, so the team disbands and the budget goes. Three years later the renewal is a new project, run by new people, rebuilding evidence that should have been produced every month. Fund the running of the controls, not just the getting of the certificate.

The second is the attestation signature. It looks like a formality. It isn't. You are confirming that scope hasn't changed significantly, and the scope attestation you signed at assessment says misleading or incomplete statements may lead to revocation. A signature without a check behind it is a liability with your name on it.

The third is the dependent certificate. DCC needs Cyber Essentials at every level and CE+ at Levels 2 and 3, and those renew every year with their own scope. If someone renews CE+ against last year's template, or a narrower one, your DCC scope is no longer covered and nobody on the DCC side knows.

## For bid managers

A certificate that expires mid-bid, or between bid and award, can cost you the contract. Ask your security lead for the certification calendar and put the DCC expiry date, and the CE and CE+ dates, in your bid pipeline.

Before you bid for work at a higher level than you hold, check whether an uplift is possible in time, or whether a Cyber Improvement Plan is the honest answer. ISN 2026/01 means a new higher-level contract raises the bar for the whole organisation, not just that contract.

If the business is about to be bought, sold or restructured, tell your security lead before you tell the market. A change of legal entity can change what the certificate covers.

## A note on frameworks

Def Stan 05-138 issue 4 is still the only framework being assessed. If you run an ISO/IEC 27001 management system, its internal audit, management review and change processes are a good home for DCC maintenance, as long as its scope matches your DCC scope, which it often doesn't ([Chapter 5](05-issue-3-to-issue-4.md)). NIST SP 800-171 and CIS Controls don't prescribe a maintenance cycle of their own; the cycle comes from the certification.

## Aces High corner

> **Notional example.** Aces High Precision, its certification bodies and its paperwork are fictional. The framed certificate in reception is real, in the sense that every firm has one.

Aces High is ten months into its Level 2 certificate. The board has approved the Dai retrofit ([Chapter 10](10-the-last-mile-to-level-3.md)) and Ffion now works through a managed Chromebook ([Chapter 11](11-flowing-down-to-subcontractors.md)). The annual attestation is due in eight weeks. Bethan, who signed the scope attestation, books a morning with Rhys to check before she signs again.

They work down the list.

The Dai retrofit is a significant change: a new controller, a new segment design and a changed exception. Rhys raised it with CB two in month six, as a plan. The CB agreed it doesn't need recertification at Level 2 but will be central to the Level 3 uplift. That's recorded. Tick.

The managed monitoring service renewed automatically. Finance had flagged it in the annual cost review, but Rhys had added "DCC: do not cancel" to the contract record after [Chapter 10](10-the-last-mile-to-level-3.md). Tick.

Ffion's arrangement went through change control. Tick.

The CE+ certificate is current. Bethan nearly moves on. Then Rhys opens it.

Cyber Essentials Plus renews every year, and Aces High's had gone back to CB one, the firm that originally drew the "head office and cloud" boundary that left out the factory ([Chapter 5](05-issue-3-to-issue-4.md), [Chapter 6](06-who-assesses-you.md)). For the DCC assessment, Aces High had widened CE+ to match DCC scope. But the renewal was booked by the office manager, from the previous year's purchase order, and CB one's new junior assessor had started from the template on file. The template was the one from before DCC.

The renewed certificate covers head office and cloud. The factory, Dai's segment, the shop-floor PCs and the quality-lab NAS are out of it again. The DCC certificate is still valid on paper. But Aces High is no longer meeting a condition of it, and the attestation Bethan was about to sign would have said otherwise.

Nobody did anything wrong. The office manager renewed a certificate. CB one assessed what it was asked to. The DCC team had moved on. Three reasonable actions, and a gap.

The fix costs a fortnight and a re-test: CE+ re-scoped to match the DCC scope, a note to CB two explaining what happened and when, and the CE+ renewal moved onto the certification calendar with Rhys's name against it. Bethan signs the attestation a week later, after the new CE+ certificate arrives.

The finding nobody expected was that the threat to DCC wasn't DCC at all. It was a different certificate, on a different cycle, renewed by someone who'd never heard of 05-138, against a template that predated the whole project.

There's one more item on Bethan's list, added that morning in pencil. The managing director has had lunch with someone from a large group that runs trains, makes chocolate biscuits and is "looking to grow its engineering portfolio". She's written "legal entity?" next to it and underlined it twice. That's [Worked example D](26-example-d-after-the-takeover.md).

## Checkpoint

- Is every control owned as part of someone's job, not a closed project?
- Have you agreed with your CB what counts as a significant change, and written it down?
- Does your change, procurement and legal process ask whether a change touches DCC?
- Are CE and CE+ current, renewed early and scoped to cover your DCC scope?
- Will the attestation be signed after a dated check, not because it's due?
- Is the original assessment pack sealed, and is renewal planned to start at month 30?

If yes, you're keeping what you earned. That's the end of Part 2. Part 3 is for bid managers, and starts with [the hierarchy of requirements](13-the-hierarchy-of-requirements.md).
