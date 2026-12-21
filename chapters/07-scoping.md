> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 7: Scoping, or if it can stop the business, it's in

Somebody has drawn a box. It's on a whiteboard, or in a slide, and it's labelled "DCC scope". Inside it are the systems that hold customer drawings, the email, and the laptops of the people who talk to defence customers. Outside it is everything else: the factory, payroll, the building, the IT support company, the parent's service desk. The box is neat. It is also, under issue 4, almost certainly wrong.

Scoping is where DCC is won or lost. Not on the controls, which are mostly familiar, and not on assessment day, which is mostly theatre if the preparation is right. On the boundary. Draw it too small and you fail, however good your controls are. Draw it honestly and you discover what your business actually runs on, which is useful whether or not you ever certify.

This is the longest chapter in Part 2, and it should be.

## What the policy says

| Source | What it says | Status |
|---|---|---|
| [Def Stan 05-138 issue 4](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), clause 1.1 | Scope is the supplier's "overarching corporate or enterprise environment", beyond the information supplied for the contract | Established |
| [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 1.4 | Whole of organisation, as applied to business-critical operations, across the single legal entity. You determine and justify what's business-critical. Where business-critical operations rely on third parties, you must show the controls are met through contractual, technical or assurance measures | Established |
| Same, para 1.5 | A certificate covers only the entity assessed, not the wider group, unless a group arrangement is justified and approved | Established |
| [DCC Scoping Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Scoping-Guidance.pdf) (v1.3) | Under-scoping "will result in a failure to achieve certification, even if all required controls have been met". Scope covers essential services and functions; HR, IT and stock management are likely in, cafeterias likely out. Use a method such as the GovAssure five lenses. Essential OT is in, with compensating controls where controls can't apply. Scope is the same at every level. A signed scope attestation is required | Established |
| Same | The DCC scope must encompass or overlap the Cyber Essentials scope; any internet-connected component in DCC scope is in Cyber Essentials scope. Unjustified misalignment fails the assessment | Established |
| [IASME DCC FAQ](https://iasme.co.uk/defence-cyber-certification/?p=89) | A parent or group can be included in scope or treated as an external supplier; either way, controls a third party meets must be shown as met, and their evidence may be needed. Essential cloud services are in scope. Scope covers your management of suppliers, not the suppliers themselves | Established |

Two phrases from those sources carry most of the weight. "Business-critical operations", which you define. And "you must show the controls are met", which applies even when someone else runs the system.

## Think of it like this

Your house insurer asks for a list of everything that matters. The obvious items go on first: the car, the jewellery, the television. Then the surveyor arrives and asks about the boiler, the roof, the electrics, the man who has a key to feed the cat, and the shed where you keep the lawnmower you'd need to sell the house.

You weren't hiding them. You just didn't think of them as things. That's what scoping finds: the things a business runs on that nobody thinks of as systems.

## The test

The Scoping Guide gives the test in plain words: what would happen if this system, process or function were unavailable for a day, a week, a month? Could the business keep operating?

Turn that into one question per item, and the boundary draws itself.

> **If it can stop the business, it's in. If it can change something that's in, it's in.**

The first half catches the systems you depend on. The second catches the people and tools that can touch them. A remote-support tool on the factory PC can change the factory. An outsourced service desk that can reset a defence engineer's password can change your identity system. Both are in, even though neither is "yours".

That second half is the one people miss. It's also the one assessors probe.

## The five lenses

IASME recommends the GovAssure five-lens method. It isn't mandatory, but it's a good way to make sure you've looked everywhere before you decide what to leave out.

| Lens | What to list | Where people usually miss things |
|---|---|---|
| Tools and technology | Every device, network, application and cloud service, connected to the internet or not | Air-gapped machines, test kit, the PC under the bench |
| Operations and logistics | The systems and processes that make and deliver your products or services | Operational technology, stock and order systems, despatch |
| Administrative functions | Internal management: HR, payroll, finance, IT, purchasing | Payroll run by a bureau; finance in a SaaS tool nobody listed |
| Operational locations | Every site and what it's for | The second unit, the storage container, home workers |
| People with access | Staff, visitors and third parties with access to information, systems or sites | Managed service providers, cleaners with keys, the parent's service desk |

Source: [DCC Scoping Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Scoping-Guidance.pdf). Established.

The Scoping Guide's own examples of things that are likely in scope are worth reading twice: payroll, building entry systems, industrial control systems, operational technology, order and stock management, and heating, ventilation and environmental controls. If your list doesn't include anything like those, look again.

## What goes in and what stays out

```mermaid
flowchart TB
    accDescr: What goes in scope. Inside the legal entity being certified, the DCC scope is its business-critical operations: production (CNC, OT, programs), administration (HR, payroll, finance), identity, email, devices and network, and sites (entry, HVAC). Non-essential things such as the canteen menu stay out. Third parties the business relies on, such as the IT support provider, cloud services and group shared services, must still show their controls are met. The Cyber Essentials scope overlaps the DCC scope: every internet-connected part of it.
    subgraph ENT["Legal entity being certified"]
        subgraph BCO["Business-critical operations (DCC scope)"]
            PROD["Production<br/>CNC, OT, programs"]
            ADMIN["Administration<br/>HR, payroll, finance"]
            IT["Identity, email,<br/>devices, network"]
            SITE["Sites<br/>entry, HVAC"]
        end
        OUT["Not essential<br/>e.g. canteen menu, vending"]
    end
    subgraph TP["Third parties the business relies on"]
        MSP["IT support provider"]
        CLOUD["Cloud services"]
        PARENT["Parent or group<br/>shared services"]
    end
    CE["Cyber Essentials scope:<br/>every internet-connected part<br/>of the DCC scope"]
    TP -- "controls must still be<br/>shown as met" --> BCO
    CE -. overlaps .- BCO
```

A few rules of thumb, all from the sources above.

Cloud services that are essential are in. "It's in Google's data centre" doesn't take it out of scope; it changes who evidences some of the controls.

Operational technology that is essential is in. The Scoping Guide uses CNC machines as its example: run them as a core service and they're in, use one occasionally for odd jobs and it may be out. Where a control can't be applied, such as anti-malware on a controller that won't take it, you explain why and show compensating controls.

Suppliers' own systems are out, but your management of them is in. You don't certify your IT provider. You do have to show that the controls they operate on your behalf are met, which in practice means contracts, their evidence, and your oversight.

Things nobody needs are out. The canteen menu, the vending machine, the meeting-room booking screen. Unless, of course, they share a network or a PC with something that isn't.

> **Myth: "Scope is where the MOD data is."** That was issue 3. Under issue 4 the scope is whatever the business needs to keep operating. MOD data usually sits inside that scope, but it no longer defines it. The IASME Scoping Guide is explicit: "The scope is not just about the data held."

## The parent-company problem

Many suppliers are part of a group. The group often provides HR, payroll, finance, a service desk, and sometimes identity: one directory, one set of accounts, one password reset process. All of that sits outside the legal entity being certified, and all of it is business-critical.

ISN 2026/01 and IASME's FAQ give you two options for each shared service, and no option to ignore it.

| Option | What it means | What you have to show |
|---|---|---|
| Include the group service in scope | The parent's service is assessed as part of your scope | The parent's controls, evidenced by the parent. The parent has to co-operate with your assessment |
| Treat the group as an external supplier | The service is outside your scope, like any other supplier | That the controls it meets for you are met: contract or intra-group agreement, the parent's evidence, and your own oversight (14xx supply chain controls) |

Either way, the parent's evidence ends up in your assessment. The difference is how formally.

The test from earlier settles most arguments about whether a shared service matters:

| Shared service | Can it stop the business? | Can it change something in scope? | In or managed as a supplier? |
|---|---|---|---|
| Group payroll | Yes, at month end | No | Managed as a supplier at least |
| Group finance system | Probably | No | Managed as a supplier at least |
| Group service desk | Yes, if nobody can log in | Yes: it resets passwords and grants access | In, or very closely managed |
| Group identity directory | Yes | Yes: it is the access control | In |
| Group email | Yes | Yes, via account recovery | In, or very closely managed |

If the group service desk can reset a defence engineer's password, it is in scope. There's no clever way round that, and you shouldn't want one: it's exactly the path an attacker would use.

And remember the entity rule. The parent's own DCC certificate, if it has one, doesn't cover you, and yours doesn't cover them, unless a group arrangement has been justified and approved ([ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A para 1.5). [Example D](26-example-d-after-the-takeover.md) walks through this in full.

## Lining up the Cyber Essentials scope

Every DCC level starts with Cyber Essentials, and Levels 2 and 3 need Cyber Essentials Plus. The two schemes have different scopes, and the DCC assessor will check they fit.

The rules from the Scoping Guide are short. Any internet-connected component in your DCC scope is in your Cyber Essentials scope, within Cyber Essentials' own rules. Air-gapped kit, entry systems and HVAC may be in DCC scope but outside Cyber Essentials. Differences are allowed, but you must document them and explain why. Unexplained misalignment is an automatic fail.

In practice this means you may need to re-scope your Cyber Essentials Plus before your DCC assessment, often to bring in the parts you excluded because they were awkward. If your Certification Body did your Cyber Essentials, that's allowed, but it goes in the conflict of interest statement ([Chapter 6](06-who-assesses-you.md)).

## What you actually do

**1. Name the legal entity.** The one that signs your defence contracts. If you have several, decide whether to certify each, or several together with a clearly defined scope.

**2. List business functions, then rank them.** Sales, design, production, quality, despatch, HR, payroll, finance, IT. For each, ask the day, week, month question. Mark each essential or not, with one line of reasoning.

**3. Run the five lenses over each essential function.** For each one, list the technology, processes, locations and people it depends on. This is where the PC under the bench turns up.

**4. Apply the second half of the test.** For everything in scope, list who and what can change it: administrators, support providers, remote tools, parent services, integrations. Each of those is in scope or managed as a supplier.

**5. Decide how each third party is handled.** In scope, or external supplier with evidence. Write down what evidence you'll need from them, and ask for it now, not in week six.

**6. Draw it.** Network and business diagrams showing what's in DCC scope, what's out, and where the Cyber Essentials scope sits. The Scoping Guide asks for exactly this, and the diagram tends to expose cables nobody knew about.

**7. Check it with your Certification Body before you start the submission.** IASME recommends it. The assessor may challenge the scope; better in week one than in the practical session.

**8. Write and sign the scope attestation.** An authorised official attests that all essential services and functions are in scope, listing sites, IT, OT, devices, data storage and the scoping diagrams. A misleading attestation can lead to revocation, so make sure whoever signs it has read it.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Business function register | Every function, essential or not, with reasoning | Scope attestation, Chapter 12 |
| Scope inventory | Sites, IT and OT systems, devices, cloud services and data stores in scope, with owners | Evidence pack (Chapter 8), asset controls 13xx |
| Third-party register | Every provider and group service the scope relies on, how it's handled, and the evidence expected | Supply chain controls 14xx, Chapter 11 |
| Scoping diagrams | DCC scope, exclusions, Cyber Essentials overlay | Scope attestation, 1203 network diagrams |
| Exclusions list | What's out and why | Assessor discussion |
| Signed scope attestation | IASME's required statement | Submission |

## Good enough looks like

| | Good enough | Not yet |
|---|---|---|
| Boundary | Drawn from business functions, with reasoning for each exclusion | Drawn from where the MOD data is |
| Third parties | Each one named, with a decision and the evidence requested | "IT support is outsourced, so that's theirs" |
| Group services | Each shared service tested against "can it stop us, can it change us" | "Group stuff is out of scope" |
| OT | Essential OT in scope, with documented limits and compensating controls | Left out because it's awkward |
| Cyber Essentials | Scope aligned, or differences documented and justified | Last year's scope, unexamined |
| Attestation | Signed by someone who's read it and could explain it | Signed by whoever was in the office |

## The trap

The first trap is scoping to the controls. A team looks at a system, realises it would struggle with half the controls, and draws the line round it. That's under-scoping with extra steps. The Scoping Guide is explicit that it fails the assessment even if every control inside the line is met. The honest route is to put the system in and explain what you've done about the controls it can't meet.

The second is forgetting who can reach in. The scope includes all the right systems but none of the people or tools with administrative access to them: the support provider's remote tool, the parent's service desk, the integration account a SaaS vendor uses. An assessor following the access paths finds them in an afternoon.

The third is scoping once. The scope was right on the day it was drawn. Then the business opened a second unit, moved payroll to a new bureau, or got bought. Scope has to be the same across levels and is checked again at renewal and attestation. If it drifts and nobody notices, the next assessor will. [Chapter 12](12-keeping-it.md) covers keeping it current.

## For bid managers

DCC certifies one legal entity, and its scope is everything that entity needs to keep operating, not just the part that serves defence customers. If the company that will sign the contract relies on a parent's services, those services affect the certificate, and the parent's own certificate doesn't automatically cover the subsidiary.

When a bid asks for your DCC scope, give it plainly: the entity, the sites and the functions covered. "Our defence business unit is certified" invites a question you may not want to answer.

## A note on frameworks

Def Stan 05-138 issue 4 sets the scope, as interpreted by ISN 2026/01 and IASME's Scoping Guide. The asset and supply chain controls (13xx, 14xx) and the network diagram control (1203) are where your scoping work becomes evidence. If you also work to other frameworks, their scopes won't match: an ISO/IEC 27001 statement of scope, a Cyber Essentials boundary and the CUI boundary NIST SP 800-171 assumes are all drawn on different principles. Draw the DCC scope from business-critical operations first, then map the others onto it and record the differences. Map once, comply many.

## Aces High corner

> **Notional example.** Aces High Precision, its machines, its suppliers and its building are fictional. No CNC machines were rebooted in the writing of this chapter.

Bethan runs the five lenses over Aces High with Rhys and the production manager. Step 2 is quick. Almost everything is essential, because an 80-person machine shop doesn't carry much that isn't. Design, production, quality, despatch, payroll and IT are in. The canteen menu is out, and nobody argues.

Step 3 turns up the expected things and a few that weren't.

| Lens | Expected | Not expected |
|---|---|---|
| Tools and technology | Google Workspace, laptops, the AWS drawing portal, the CNC machines | A network storage box in the quality lab holding every CNC program Aces High has ever run. Nobody had listed it because it "just works" |
| Operations and logistics | The CNC line, stock control | The coordinate measuring machine that signs off every fetlock joint. It runs its own PC, which also runs Windows XP, and is Dai's younger brother in all but name |
| Administrative functions | HR and finance in SaaS tools | Payroll run by an external bureau, which logs into a portal with a single shared Aces High account |
| Operational locations | The main unit | A shipping container behind the unit holding spare tooling and an old server Rhys "decommissioned" in 2021 and never switched off |
| People with access | Staff, visitors | The IT support provider used out of hours, with administrator access to everything and a remote-support tool installed on the PC that loads Dai |

Step 4 is where the finding sits. Rhys lists who can change things in scope. The out-of-hours IT support provider can change everything: it has an administrator account in Workspace, and its remote-support tool is installed on the shared PC that loads Dai. That PC, as Chapter 5 found, has a cable into the office network and a cable into the factory. So a provider in another town, with an account nobody had reviewed since 2022, can reach Dai over the internet.

None of the previous SAQs had mentioned the provider, because it never touched MOD data. Under issue 4, it's a third party with administrative access to a business-critical system, and the supply chain controls (1400, 1401) apply. Bethan asks for its evidence. It sends a Cyber Essentials certificate that expired in March.

The scope Aces High finally draws includes the factory network, Dai, the measuring machine, the quality lab storage, the container (until the old server is genuinely switched off and removed, which Rhys does that afternoon), and the IT provider as an external supplier with an access review and a new contract clause. The payroll bureau stays an external supplier, but the shared account goes.

Dai is in scope. He runs the fetlock line, he can't be patched and he can't take anti-malware. The plan is to take him off the dual-homed PC, give him his own segment with a one-way transfer for programs, remove the remote-support tool and document compensating controls for everything he can't meet. Whether an assessor will call those compensating controls fully met is the question [Example B](24-example-b-standalone-certification.md) answers. It matters more than it sounds, because at Level 3, "partially met" is a fail.

## Checkpoint

- Is your scope drawn from business functions, with a reason for every exclusion?
- Have you listed everyone and everything that can change something in scope, including support providers and group services?
- Does each third party have a decision (in scope or external supplier) and evidence requested?
- Is your Cyber Essentials or Cyber Essentials Plus scope aligned with your DCC scope, or are the differences documented?
- Have you checked the scope with your Certification Body before writing the submission?
- Has an authorised person signed the scope attestation, having read it?

If yes, you know what you're certifying. Next: [building the evidence pack](08-building-the-evidence-pack.md) for everything inside the line.
