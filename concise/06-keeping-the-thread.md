> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 6: Keeping the thread, or what's this setting for?

Six months after the project ends, an engineer finds a setting that's breaking a printer. They ask what it's for. If nobody can say, one of two things happens. They leave it, and the printer stays broken. Or they turn it off, and you find out at the next assessment.

Building the trace is the interesting part. Keeping it is the part that pays. This chapter is how I'd do it. The lists are mine, the central idea is borrowed and credited below, and you can do it in a spreadsheet or something grander.

## Four questions it has to answer

| Question | Who asks it |
|---|---|
| What proves this control is met? | An assessor |
| Why is this setting here? | An engineer |
| What breaks if I change this? | Whoever approves changes |
| What isn't covered? | You, before any of the others do |

If your records answer those four, you have traceability. If they answer only the first, you have an evidence folder.

## Four short lists

One enormous table is how this usually goes wrong. I'd keep four lists, joined by their IDs.

| List | One row per | What to record |
|---|---|---|
| Controls | 05-138 control | ID, level, CAF principle, owner, any number you've chosen |
| Links | Join between a control and a middle-layer item | Both IDs and versions, whose mapping it is, and whether it covers the control in full or in part |
| Implementations | Group of settings, or procedure, on one platform | Baseline and version, the middle-layer item it serves, deviations, owner |
| Evidence | Report or record | Which implementation it proves, where it lives, its date, when it's next due |

Exceptions go in the third list, as implementations of a different kind. That way they're counted.

```mermaid
flowchart TB
    accDescr: How the four lists join. A control, such as 2408, has a link to a middle-layer item, such as 3.1.10, marked full or part. The middle-layer item is served by an implementation on each platform, such as the Windows 11 lock settings, or by an exception. Each implementation is proved by evidence, such as a dated drift report. Reading down answers what proves this control. Reading up answers why is this setting here.
    A["Control<br/>2408, screen locking"] --> B["Link<br/>to 3.1.10, Rev 3<br/>MOD mapping, full"]
    B --> C["Implementation<br/>Windows 11 lock settings<br/>900 seconds"]
    B --> D["Implementation<br/>Exception 1: machine tool<br/>locked room instead"]
    C --> E["Evidence<br/>Drift report, monthly"]
    D --> F["Evidence<br/>Exception review, yearly"]
```

**Group the settings.** Nobody needs hundreds of them traced one by one. "Windows 11, screen lock" is a group. So is "Workspace, sign-in". If it's difficult, it won't get done.

**Point at evidence, don't collect it.** The patch report lives in the patching tool. The list says where, and when it was last looked at. Spreadsheets are outputs, not masters.

**Say "part" out loud.** The most useful column is the one that admits a link is only partial. It's where next year's work comes from.

## Walk it both ways

Do this before every assessment, and once in between.

**Downwards.** Take each control at your level. Does it reach at least one implementation on every platform it applies to, and does each of those reach evidence that's in date? A control that stops halfway is a gap. Often it's a scope gap: the thread reaches the laptops and never gets to the factory.

**Upwards.** Take a sample of real settings from real machines. Can you get from each one to a control? A setting with no parent is either answering a threat nobody wrote down or isn't needed. Find out which, then write it down or take it out. No requirement, no threat, no control.

The second walk is the one people skip. It's also the only one that starts from what's on the machine, not from what you believe is there.

I didn't invent this. Security architects will recognise it from SABSA®, the enterprise security architecture method by John Sherwood, Andrew Clark and David Lynas. Its [white paper](https://sabsa.org/white-paper-requests/) (W100) calls it two-way traceability. Going down tests completeness: has every business requirement been met? Coming back up tests justification: is every component needed? (Established.) What I've changed is the top. SABSA starts from what the business needs. Here the contract has already handed you the requirement, as a level and a list of controls.

You don't need the rest of SABSA to use the idea, and I wouldn't ask an 80-person supplier to take on the whole method for DCC.

## What breaks it

**Something above changes version.** CAF 3.1 becomes 4.0, 800-171 Rev 2 becomes Rev 3, a benchmark is reissued. If your links carry a version, that's a filter and an afternoon. If they don't, it's archaeology.

**Something below drifts.** A baseline describes the day you applied it. Check regularly that it's still true, including on the laptops of the people who approve exceptions.

**A platform arrives.** Somebody buys a service with a credit card. Make "which baseline, or which exception?" a question in purchasing, and the thread starts on day one.

**An exception goes quiet.** Every one needs a date to look again. An exception without a date is a decision to stop thinking about it.

**The owner leaves.** Assign rows to roles. Then somebody inherits them.

## How much is enough

Not every control deserves the same care. I'd start with the ones that fail loudest: multi-factor authentication, patching, privileged access, backups, logging, and anything that touches your oldest machine. Get ten threads unbroken from end to end before you start the eleventh.

Ten complete threads teach your organisation the method. A hundred and thirty-nine half-finished ones teach it that this is paperwork.

**More in the full book:** [building the evidence pack](https://framey666.github.io/DCC-Field-Guide/08-building-the-evidence-pack/) and [keeping it](https://framey666.github.io/DCC-Field-Guide/12-keeping-it/).
