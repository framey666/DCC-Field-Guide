> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Start here

This is the short version. The [full DCC Field Guide](https://framey666.github.io/DCC-Field-Guide/) covers getting and keeping Defence Cyber Certification (DCC) from first tender to third-year attestation. This edition follows one thread: how to take a control in Def Stan 05-138, carry it down to a setting on a real machine, and be able to walk back up again.

It grew out of Part 4 of the full book, which is the part that is my opinion. Everything else has been cut to the few facts you need to follow the thread.

> **This edition is the author's view.** Facts carry a link to their source, or the word "established". Where I'm assuming something, I say so. The rest is a position, and you're free to disagree with it.

## The argument, in one page

1. **Start from one record.** For a UK defence supplier that's Def Stan 05-138 issue 4, because it's what DCC certifies. Its skeleton is the NCSC's Cyber Assessment Framework (CAF), and knowing that makes it much easier to read.

2. **Come down in three layers.** 05-138 says what must be true. A middle layer, either NIST SP 800-171 or CIS Controls, says what that means technically. Platform baselines say which setting, on which machine.

3. **Keep the thread unbroken.** Every setting traces up to a control, and every control traces down to a setting, a process or a written exception, with evidence at the end. If you can't follow it both ways, you have two piles of paper.

4. **Map, don't adopt.** Every other framework is a column beside the record. A mapping is a claim that two things are related. It isn't proof that one satisfies the other.

5. **Leave 800-53 on the shelf.** Without a baseline, tailoring and a threat behind it, nobody can trace it to anything. It's a hammer to crack a nut. If you must have NIST, use 800-171.

6. **Do the same for the product.** DCC tells a buyer about you. The thing you deliver needs its own thread, from a threat to a test.

I don't pick a winner for the middle layer. Your circumstances can, and Chapter 4 has a short table that does it for you.

If you only remember one line, make it the house rule underneath all six:

> **No requirement, no threat, no control.**

## Who it's for

Supplier security leads who already know what a control is, and who have to turn a standard into something IT can build and an assessor can check.

## How it's laid out

| Chapter | What it settles |
|---|---|
| [1. Just enough DCC](01-just-enough-dcc.md) | The facts the rest depends on |
| [2. Reading the standard](02-reading-the-standard.md) | How 05-138 is built, and what it takes from the CAF |
| [3. One framework of record](03-one-framework-of-record.md) | What "mapped to" means, and how to build the register |
| [4. Three layers](04-three-layers.md) | From standard to setting, and choosing the middle |
| [5. Following a control down](05-following-a-control-down.md) | Four worked traces, and a table of eleven |
| [6. Keeping the thread](06-keeping-the-thread.md) | What to record, and how to keep it true |
| [7. The trouble with 800-53](07-the-trouble-with-800-53.md) | Why it can't be traced, and what to use if it must be NIST |
| [8. The product needs a thread too](08-the-product-needs-a-thread-too.md) | The same method for what you deliver |
| [9. Aces High does it](09-aces-high-does-it.md) | One worked story, start to finish |
| [10. Monday morning](10-monday-morning.md) | The order to do it in, and wording to copy |

There's one worked example instead of a corner in every chapter. The checklists and the detailed sourcing are in the full book, and most chapters here end with a link to where.
