> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 11: Flowing down to subcontractors, or don't pass on what you were handed

The email goes out on a Friday afternoon, to every supplier on the approved list. "As part of our commitment to defence cyber resilience, all suppliers are required to achieve Defence Cyber Certification at Level 3 within six months." It's signed by the managing director. It took four minutes to write.

By Monday, the heat-treatment firm has asked whether it can keep the work if it doesn't. The office-supplies company has asked what DCC is. The firm that actually holds your most sensitive files hasn't replied, because nobody thought to send it the email. It isn't on the approved list. It's a person.

In [Chapter 3](03-how-the-level-is-set.md) you watched a prime copy its own level onto a subcontract that didn't need it. This chapter is about not doing the same thing to the people below you, and about finding the one that does need it.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [ISN 2026/04](https://assets.publishing.service.gov.uk/media/6a33e9d900ff27f06e3efa3e/ISN_2026-04_SAL_and_Contractual_Security_Condtions.pdf), para 20 | DEFCON 658 requires you to ensure your supply chain complies with Def Stan 05-138 by flowing DEFCON 658 down. When you flow it down, you are the buyer and you complete the Risk Assessment in the Supplier Cyber Protection Service tool | Established |
| Same, paras 17, 18 and 34 | Flow down the contractual security conditions on classified work, including DEFCON 660 for OFFICIAL-SENSITIVE. Notify the Authority of UK subcontracts. Seek approval before subcontracting OFFICIAL-SENSITIVE work overseas | Established |
| [ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf), paras 5 to 7 | A valid DCC certificate at a level equal to or higher than the one required satisfies the 05-138 requirement under DEFCON 658 | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 2.3 | A supplier on several contracts with different levels certifies at the highest one | Established |
| [DCPP Industry Buyer and Supplier Guide](https://www.gov.uk/government/publications/dcpp-cyber-security-model-industry-buyer-and-supplier-guide) (2018), paras 18 and 26 | The subcontract's profile depends on what MOD information it receives, and will usually be lower than the prime's. A High prime contract does not make every subcontract High. Flow-down continues tier by tier until nothing sensitive moves | Established for CSM v1 to v3. That the principle still holds under v4 is an assumption: the [current CSM guidance](https://www.gov.uk/guidance/cyber-security-model) says requirements are "risk-based and proportionate" but no longer spells out flow-down |
| [One year of DCC](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/) (May 2026) | MOD asked all industry partners to reach Level 0 by 31 December 2026, and asked for subcontractor timescales to be set appropriately. Where a lower tier needs a higher level, that should be scheduled for after that date | Established as a request. It doesn't replace the Risk Assessment for each subcontract (author's view) |
| [CSM guidance](https://www.gov.uk/guidance/cyber-security-model) (10 Dec 2026) | A Cyber Improvement Plan "may be considered" where a supplier doesn't yet hold the required level, at the buyer's discretion | Established. On a subcontract, you are the buyer |
| [DCC Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) v2.2, control 1400 | Control 1400 assesses how you manage risk from all your suppliers. It "does not assess DEFCON 658 obligations flowed down to subcontractors". You aren't obliged to make your suppliers get DCC | Established |

That last row is the one to read twice. Your own DCC assessment checks that you manage supplier risk. It does not check that you flowed DEFCON 658 down properly. That obligation lives in your contract, and the person who checks it is your customer, usually after something has gone wrong.

## Think of it like this

You've been asked to look after a neighbour's house keys. You don't then give a copy to your window cleaner, your dog walker and your cousin, with a note saying "guard these with your life". You work out who actually needs to get in, give them what they need for the job, and make sure each of them knows what they're holding.

The dog walker needs the back door. The window cleaner needs nothing. And the cousin who's staying for a fortnight needs the lot, so the cousin gets the talk.

## Two lists, not one

Most firms have one list: approved suppliers. DCC needs you to think in two, and they overlap.

| | Suppliers | Subcontractors |
|---|---|---|
| Who | Anyone you depend on: cloud, IT support, payroll, couriers, raw material | Anyone delivering part of a MOD requirement for you |
| What governs it | Controls 1400 and 1401 in your own DCC scope | DEFCON 658, DEFCON 660 and your SAL, flowed down by contract |
| Who checks | Your CB, at assessment | Your customer, through the contract |
| What you do | Risk-assess, set requirements, monitor, act on failure | Complete a Risk Assessment per subcontract, flow down the conditions, accept certificates or agree a CIP |
| The question | "Could this supplier hurt us?" | "What MOD information does this subcontract need, and what level protects it?" |

Your managed IT provider is a supplier. Your heat treater, if it works on MOD parts, is a subcontractor. A freelance programmer who writes CNC programs from defence drawings is both, and is usually on neither list.

## What you actually do

```mermaid
flowchart TD
    accDescr: Flow-down decision flow. List every party that receives MOD information or delivers part of a MOD requirement. If it receives no MOD-identifiable information, manage it as a supplier under controls 1400 and 1401. If it does, it is a subcontract: complete a Risk Assessment, which sets the level by what it receives, not by your own level. If it holds DCC at that level or higher, accept the certificate and record the expiry. If not, agree a Cyber Improvement Plan if it has a credible plan, otherwise send less or find another subcontractor. Then flow down DEFCON 658, DEFCON 660 and the SAL aspects, notify the Authority, and re-assess on change.
    A["List every party that receives MOD information<br/>or delivers part of a MOD requirement"] --> B{"Does it receive<br/>MOD-identifiable information?"}
    B -- No --> S["Supplier only<br/>Manage under 1400 and 1401"]
    B -- Yes --> C["Subcontract<br/>Complete a Risk Assessment in SCPS-AT"]
    C --> D["Level set by what this subcontract receives,<br/>not by your own level"]
    D --> E{"Holds DCC at<br/>that level or higher?"}
    E -- Yes --> F["Accept the certificate<br/>(ISN 2026/02). Record expiry"]
    E -- No --> G{"Credible plan<br/>to get there?"}
    G -- Yes --> H["Agree a CIP as buyer<br/>Track it like your own"]
    G -- No --> I["Reduce what you send,<br/>or find another subcontractor"]
    F --> J["Flow down DEFCON 658, DEFCON 660<br/>and SAL aspects in the subcontract"]
    H --> J
    J --> K["Notify the Authority.<br/>Re-assess on change"]
```

1. **Find everyone who touches MOD information.** Start from the information, not the supplier list. Follow each drawing, model, program and specification from the day it arrives to the day it's destroyed, and write down every organisation and person who gets a copy. Include freelancers, the parent company, and anyone with remote access to the system where it sits.

2. **Sort them into suppliers and subcontractors.** A party that receives MOD-identifiable information to deliver part of the work is a subcontract for CSM purposes (assumption, from the 2018 guide's rule that the model follows MOD information down the chain). A party you merely depend on is a supplier, managed under 1400 and 1401. Some are both. The bar is what they receive and do, not what the purchase order calls them.

3. **Run a Risk Assessment for each subcontract.** You are the buyer. Answer for what this subcontract receives, not for what your contract receives. A firm that gets a part number and a heat-treatment spec is not holding what you hold. The level that comes back is the level you flow down. (Assumption, from the 2018 guide's principle: it will usually be lower than yours. If it isn't, check your answers before you check your subcontractor.)

4. **Reduce before you require.** The cheapest way to lower a subcontractor's level is to send them less. Strip geometry they don't need, send a route card instead of a model, keep the master files on your side and give them a view. Every file you don't send is a control they don't need.

5. **Accept certificates, and record their expiry.** Under ISN 2026/02, a valid DCC certificate at the required level or higher is enough. Ask for the certificate, confirm it with the certification body that issued it, and put the expiry date in the same diary as your own. A certificate that lapsed in March is not evidence in June.

6. **Decide on CIPs as a buyer would.** If a subcontractor isn't there yet, you can agree a CIP. The MOD treats that as the buyer's discretion, and on a subcontract the buyer is you. Agree it in writing, with dates, and track it as closely as you'd want your own tracked. If it slips, it's your contract the risk sits under.

7. **Flow down the conditions, all of them.** DEFCON 658 with the level from the Risk Assessment. DEFCON 660 and the OFFICIAL and OFFICIAL-SENSITIVE security conditions where the work carries them. The relevant aspects of your Security Aspects Letter. Then notify the Authority of the subcontract, as ISN 2026/04 asks.

8. **Re-assess when things change.** A new part, a new drawing, a new way of sending files, a subcontractor bought by someone else. Any of these can change what moves, and so the level. Put it in your change process, not in an annual tidy-up.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Information flow map | Every party that receives MOD information, what they get and how | Step 2, scope ([Chapter 7](07-scoping.md)) |
| Subcontract register | Each subcontract with its Risk Assessment reference, level, certificate or CIP, and expiry | Contract management, renewal ([Chapter 12](12-keeping-it.md)) |
| Supplier risk register | Suppliers under 1400 and 1401, risk-tiered, with requirements and review dates | Your own DCC evidence |
| Flow-down clause set | Standard DEFCON 658, DEFCON 660 and SAL wording for subcontracts | Purchasing |
| CIP tracker | Each agreed subcontractor CIP, its milestones and status | Customer reporting |

The subcontract register is the one your customer will ask for. The supplier risk register is the one your assessor will ask for. Keep them as two views of one list, so a party that moves from one to the other doesn't fall between them.

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Starting point | The information flow | The approved supplier list |
| Level | One Risk Assessment per subcontract | Your own level, copied to everyone |
| Data | Each subcontractor gets only what the job needs | Full models sent "in case" |
| Evidence | Certificate confirmed with the issuing CB, expiry diarised | A logo in an email signature |
| CIPs | Written, dated, tracked monthly | "They said they're working on it" |
| People | Freelancers and the parent company on the list | "They're not really a supplier" |

## The trap

The first trap is copying your level down. It feels responsible and costs you nothing to write. It costs your small subcontractors a great deal, some of them will walk, and the ones who stay will certify at a level that tells you nothing about the risk you actually gave them. The level is meant to follow the information. If it follows the letterhead instead, you've misread the system.

The second is the supply-chain control. Your own DCC assessment passes 1400 and 1401 because your supplier risk process is sound. Everyone relaxes. But IASME says plainly that 1400 does not assess your DEFCON 658 flow-down. A clean DCC report tells you nothing about whether your subcontracts carry the right clauses.

The third is the invisible subcontractor. Freelancers, contract designers, the parent's shared services, the firm that hosts your file transfer. None of them are on the approved list because none of them were bought through purchasing. They are often the ones holding the most.

## For bid managers

Your bid will be asked how you manage cyber risk in your supply chain. "All our suppliers are required to hold Level 3" sounds strong and reads, to an experienced buyer, as "we haven't done the work". A better answer names the method: each subcontract risk-assessed, level set by what it receives, certificates checked, CIPs tracked.

Watch for subcontractors who are essential to the bid but can't reach the level the Risk Assessment gives them. Find them early. Your options are to send them less, support them through a CIP, or replace them. All three take longer than the bid window if you discover the problem in week five.

And if you're bidding as a subcontractor yourself, read [Chapter 3](03-how-the-level-is-set.md) again. You can ask the prime how they set your level.

## A note on frameworks

Def Stan 05-138 issue 4 is the requirement. The MOD's own [mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) maps 1400 to CAF A4.a and to NIST SP 800-171 revision 3 requirements 3.16.3 and 3.17.1 to 3.17.3, and 1401 to 3.1.20 and 3.16.3 (established). The mapping has no CIS column; my own reading is that CIS Control 15, service provider management, covers much the same ground (author's view). If you already run supplier management to either, that process will usually evidence 1400 and 1401 well.

Neither framework will do your DEFCON 658 flow-down for you. That's a contract mechanism specific to UK defence, and no general framework knows about the SCPS tool or DEFCON 660.

## Aces High corner

> **Notional example.** Aces High Precision, its suppliers and its freelancers are fictional. Any resemblance to a heat-treatment firm you know is because all heat-treatment firms are, in some sense, the same heat-treatment firm.

Aces High has its Level 2 certificate ([Chapter 9](09-assessment-day.md)) and a board decision to go for Level 3 ([Chapter 10](10-the-last-mile-to-level-3.md)). The managing director, energised, drafts the Friday email. Bethan intercepts it in the outbox and asks Rhys to do it properly first.

Rhys starts from the supplier list. It has 140 entries, from the steel stockholder to the company that services the coffee machine. Then he remembers [Chapter 7](07-scoping.md) and starts again from the information instead. He takes one Mk 2 Pony fetlock joint and follows its files from the day the drawing arrives on the portal to the day the part ships.

Six organisations and one person get something.

| Party | What they get | How | List they're on | Risk Assessment result |
|---|---|---|---|---|
| Heat treater (12 staff) | Part number, material, heat-treatment spec | Paper route card with the parts | Approved suppliers | Level 0 |
| Anodising shop | Part number, finish spec | Paper route card | Approved suppliers | Level 0 |
| Inspection bureau | Full 3D model and tolerances, for overflow CMM work | Emailed STEP files | Approved suppliers | Level 2 |
| Courier | Sealed boxes | Collection | Approved suppliers | Not applicable |
| Out-of-hours IT provider | Admin access to everything | Remote-support tool | Approved suppliers | Supplier only (1400, 1401). Already in scope |
| Payroll bureau | Staff data, no MOD information | SaaS | Approved suppliers | Supplier only |
| Ffion, freelance CAM programmer | Full fetlock geometry, writes Dai's programs | Personal Gmail, home laptop | Nowhere | Level 2 |

The levels in that last column are notional. In real life the tool decides, based on what you answer. The point is the spread.

Had the Friday email gone out, the heat treater and the anodising shop, which receive a part number on a piece of paper, would have been told to reach Level 3. The heat treater had already said it would rather lose the work. The courier would have been asked to certify a van.

And Ffion would have been told nothing at all. Ffion isn't a supplier in purchasing's eyes. She invoices monthly as a sole trader and has done since 2016, when the last in-house CAM programmer retired. She receives the full geometry of an OFFICIAL-SENSITIVE part ([Chapter 2](02-translating-mod-language.md)) to a personal Gmail account, on a laptop her teenager also uses for homework, and sends back the programs that run on Dai. She is the single most sensitive point in Aces High's supply chain, and she was on no list at all.

The inspection bureau is the second surprise. It's a perfectly respectable firm that already holds DCC Level 2 for another customer. That's equal to the level its Risk Assessment gives, so under ISN 2026/02 Rhys accepts the certificate, confirms it with the issuing certification body and diarises the expiry. Total effort: twenty minutes.

Ffion is harder. A sole trader working from home is not going to certify at Level 2 in any sensible timeframe. So Rhys does the cheap thing first and reduces what moves. Ffion gets an Aces High Workspace account with a managed Chromebook, enrolled in MDM. The geometry stays on Aces High's side; she works through a remote session to a CAM workstation in the factory, and the programs go to Dai through the one-way transfer station like everything else. Re-run with Ffion inside Aces High's own scope, as a contractor with an Aces High identity and device, the subcontract no longer needs its own certificate. (Assumption: whether a sole trader working entirely inside your environment is a subcontract or part of your scope is a question for your customer and your CB. Ask both.)

Rhys flows DEFCON 658, DEFCON 660 and the relevant SAL aspects down to the inspection bureau, adds the bureau to the notice to the prime, and flows Level 0 down to the heat treater and the anodiser. That's three controls, and the MOD has [asked every supplier](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/) to reach Level 0 by the end of 2026 anyway. The heat treater, relieved, stops looking for other customers.

The finding nobody expected was that the risk wasn't in the supply chain at all, in the sense purchasing meant it. It was in a person who'd been part of the firm for ten years without ever being on a list. The Friday email would have cost two good subcontractors and missed her entirely.

## Checkpoint

- Have you traced MOD information to every party that receives it, starting from the information rather than the supplier list?
- Is each subcontract's level set by its own Risk Assessment, not copied from yours?
- Have you reduced what each subcontractor receives before setting requirements?
- Are certificates confirmed with the issuing CB, with expiry dates diarised?
- Do your subcontracts carry DEFCON 658, DEFCON 660 and the relevant SAL aspects, and has the Authority been told?
- Are freelancers, contractors and parent-company services on the list?

If yes, your supply chain matches the risk it carries. Next: [keeping it](12-keeping-it.md).
