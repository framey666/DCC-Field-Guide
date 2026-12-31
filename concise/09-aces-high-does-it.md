> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 9: Aces High does it, or everyone knew about Dai

> **Notional example.** Aces High Precision, its customers, its staff and its horse are fictional. The phrase "comply with NIST SP 800-53" is not, and can be found in the wild.

![Line drawing of the Mk 2 Mechanical Pony: a panelled robot horse with a saddle and a "Mk 2" plate, its fetlock joints picked out in orange.](assets/art/pony.svg)

Aces High Precision is an engineering firm in south Wales, about 80 staff. It machines titanium fetlock joints for the Army's Mk 2 Mechanical Pony, a carbon-fibre cavalry horse. It holds DCC Level 2. Its oldest CNC machine, Dai, runs Windows XP, and nobody dares reboot him.

Rhys runs IT. He maintains three spreadsheets of security controls, Bethan in operations maintains two more, and nobody is sure who maintains the sixth.

## The record

Rhys merges them into one register, with 05-138 as the rows. He imports the MOD's mapping, joins it on the control ID, and counts. He gets 99, 137 and 143 controls at Levels 1, 2 and 3. The standard has 101, 139 and 144.

It takes him an hour to find out why. One control is flagged at the wrong level in the mapping. The rest is his own spreadsheet. The mapping numbers its first two rows 1 and 2, his register has 0001 and 0002, and the join has silently thrown both away. They're Cyber Essentials and Cyber Essentials Plus, the two certificates the whole thing rests on.

He fixes the join, keeps the levels from the standard, and writes the version of each framework at the top of its column.

## The middle

He needs a middle layer, and a new contract settles it. A prime with US Army work wants a bracket made. The drawing is controlled information, and the contract brings in CMMC. That names NIST, so Aces High stops at the first row of the table and takes 800-171.

Rhys isn't worried, because he already has an 800-171 column. It's the wrong one. The MOD's mapping uses Rev 3 and CMMC assesses against Rev 2. He adds a second column, labels it as his own, and points it at the same evidence. Then he writes down that CIS Controls was the close alternative, and why. That's the right answer for Aces High. It isn't a general one.

## The baselines

He lists eleven platforms. Seven have a CIS Benchmark. Two have a decent vendor guide. That leaves the PC that runs the measuring machine, and Dai. Both are on Windows XP, with no maintained baseline and no prospect of one.

![Line drawing of Dai: a boxy CNC machine with a nameplate, a cobweb in one corner and a USB stick on top. His old monitor wears a sticky note that says "DO NOT REBOOT".](assets/art/dai.svg)

They become exceptions 1 and 2, on the same rows as the laptops. Each has its own network segment, one-way file transfer, restricted physical access, a named person who has accepted the risk, and a date to look again.

## The walk down

Bethan picks controls and Rhys follows them. Most threads hold. Then she picks backups.

The register says 2505 is met. The thread goes to 3.8.9 in 800-171, then to the encryption setting on the backup service, then to a screenshot. It's a perfectly good thread, and it proves the backups are encrypted. She asks when anybody last restored one.

Last month, says Rhys. They restore something every quarter, time it, and write it up. The records are in a folder that nothing points to, because 800-171 never asked for them.

So the control was met, and the trace couldn't show it. An assessor following that thread would have seen encryption and stopped. Rhys marks the link "part", hangs the restore records from the 05-138 row, and goes looking for others like it. He finds four.

## The walk up

Then he goes the other way and runs a drift report on the Windows 11 laptops. All of them match the baseline except two.

One belongs to the finance director, who had asked for the screen lock to be relaxed for presentations. The other belongs to Rhys, who had switched something off to test it in 2025 and forgotten.

Everyone knew about Dai. What nobody had expected was that the people with the authority to approve exceptions were the ones whose machines had quietly drifted.

## The product

Meanwhile there's a bid for the Mk 3, which has sensor housings with firmware in them. For the first time, Aces High would be delivering something with code in it. The statement of work has one line on security: "The firmware shall be developed in compliance with NIST SP 800-53."

Gethin, the bid manager, asks which baseline, which tailoring and which threats. A week later the answer comes back: "Moderate baseline." That's 287 controls and enhancements for a housing that reports joint wear.

So he picks up the phone and reaches the prime's product security engineer. She's apologetic. The clause came from a template. What she needs is five things: signed firmware checked at boot, no default or hard-coded passwords, a software bill of materials with each release, a way to report vulnerabilities, and a patching process for units in the field.

The prime didn't want 800-53 either. The catalogue had been standing in for five worries that nobody had written down.

Each worry becomes a requirement with a test. Tracing the first one, they ask where the signing key is. It's in a file on the workstation of Owain, who writes the firmware. The workstation is patched, monitored, backed up and in scope. It did very well in the DCC assessment. The key was protected exactly as well as a spreadsheet.

It moves to a hardware token that needs two people to use it. The prime accepts the five requirements as a replacement schedule. It's two pages long, and the 287-row spreadsheet is never built.

**More in the full book:** five longer [worked examples](https://framey666.github.io/DCC-Field-Guide/23-example-a-the-lost-bid/), including the bid Aces High loses, the climb to Level 3 and what happens after it's bought.
