> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 10: Monday morning, or pull one thread

You could plan this as a programme, with a steering group. I'd start with one control and see how far you get before lunch.

## In this order

1. **Trace one control by hand.** Take 2201, multi-factor authentication. Follow it from the standard to every platform in your scope, and on to evidence. Wherever you get stuck is your first finding.
2. **Read your contracts.** Note which frameworks each one names, and in which clause. That tells you your level, and whether NIST is really required.
3. **Build the register from the standard.** One row per control, IDs as text, levels from Table 1. Count them: 3, 101, 139, 144.
4. **Give each principle an owner.** Not each control, and not all of them to IT.
5. **Choose the middle layer, if you need one.** Use the table in [Chapter 4](04-three-layers.md). Write down which row you stopped at, and why.
6. **Import the mappings, with versions.** Read both ends of the links you're going to rely on, and mark the partial ones.
7. **List your platforms.** Each gets a baseline or an exception. Do the awkward ones first, because they take longest.
8. **Finish ten threads.** Then walk them both ways.
9. **Do the rest, and set the dates.** Drift checks, exception reviews, evidence due dates.
10. **Search your bid library for "adopted", "follow" and "comply with".** Fix what you find.

Steps 1, 2 and 10 cost almost nothing.

## Wording to copy

These are mine, not the MOD's. Have your commercial team fit them to the contract.

**When you're asked how you implement the controls**

> Our controls are Def Stan 05-138 issue 4, certified through DCC at Level [N]. Each technical control traces through [800-171 Rev 3 or CIS Controls v8.1] to a configuration baseline for each platform, with deviations and exceptions recorded and owned. We can show any control down to its evidence, or any setting back to its requirement.

**When a customer names 800-53 without a baseline**

> Please confirm which NIST SP 800-53B baseline applies, what tailoring has been carried out, and which threats or requirements it addresses. If none has been defined, we propose to agree a schedule of specific security requirements for this deliverable, each mapped to Def Stan 05-138 issue 4 and, where helpful, to named NIST controls.

**When NIST is required and the clause can't go**

> We propose NIST SP 800-171 [Rev 2 or Rev 3] as the applicable control set. It is derived from the SP 800-53 Moderate baseline and already tailored for contractors. We hold it as a mapping from our Def Stan 05-138 controls.

**When you're writing the contract**

> The Contractor shall meet Def Stan 05-138 issue 4 at Level [N]. Where specific additional controls are required for the deliverable, they are listed in Schedule [X], each with the threat it addresses, the 05-138 control it extends and how it will be verified.

Don't use any of them unless they're true. If your tender response is incorporated into the contract, a sentence from a book becomes a sentence you have to evidence.

## Five questions

- Can you follow any 05-138 control down to evidence that's in date?
- Can you follow any setting up to a control?
- Does every in-scope platform have a baseline or a written exception?
- Does every reference to another framework say which version?
- Is there a control you can't link to a requirement or a threat? What's it for?

If you have good answers to those, you have a control set you can explain. That's worth more than a longer one.

When you need the rest, such as evidence packs, assessment day, keeping the certificate and writing the bid, the [full guide](https://framey666.github.io/DCC-Field-Guide/) is free and online.

Right then. Put the kettle on.
