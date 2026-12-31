> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 5: Following a control down, or four threads and what they teach

The method is easy to agree with and harder to do, so here it is being done. Each trace starts at a CAF principle and ends at something an assessor can look at. I've picked four that behave differently, because the awkward ones teach more.

Two notes on sources. The CAF and 800-171 references are the MOD's, from its [mapping document](https://www.gov.uk/government/publications/mapping-document-cyber-security-for-defence-suppliers-def-stan-05-138-issue-4), so they're CAF 3.1 and 800-171 Rev 3. (Rev 3 writes 3.1.10 as 03.01.10. Same thing.) The CIS references are my own, to v8.1, because the MOD doesn't publish any. The settings are illustrations.

## Screen locking: everything lines up

| Layer | Reference | What it settles |
|---|---|---|
| CAF | B4, system security | Are systems protected, in practice? |
| 05-138 | 2408 | Sessions lock by themselves after a set period |
| Middle | 800-171 3.1.10, or CIS 4.3 | A device lock, after a period you define |
| Baseline | Windows: machine inactivity limit | 900 seconds or fewer, and not zero |
| Evidence | Policy export and drift report | Every enrolled device, with a date |

05-138 leaves the period to you. IASME's [Applicant Guide](https://iasme.co.uk/defence-cyber-certification/DCC-Applicant-Guide-Levels-0-3.pdf) then asks whether it's 15 minutes or less, which is 900 seconds. So the number in the registry has a reason, and you can show it.

**What it teaches:** somebody has to choose the number. Write it down once, on the 05-138 row, and make every layer below use the same one.

## Backups: the middle is thinner than the top

| Layer | Reference | What it settles |
|---|---|---|
| CAF | B5.c, backups | Could you recover? |
| 05-138 | 2505 | Encrypted, integrity-checked, off site, and restored regularly to prove it |
| Middle | 800-171 3.8.9 | Encryption only |
| Middle | CIS 11.2 to 11.5 | Automated, protected, isolated and tested |
| Baseline | Backup platform | Encryption on, a copy nobody can alter, a restore schedule |
| Evidence | Configuration, job log, restore test record | The date, what was restored and how long it took |

The MOD maps 2505 to 3.8.9. That requirement is about cryptographic protection of backups. If you built from 800-171 alone, you could do everything it asks and never once restore a file.

It's a clear example of the weakness I mentioned in the last chapter. 800-171 was written to keep information confidential, and recovery isn't its job. It's no reason to avoid it. It does mean you mark this link "part", and build the rest from the 05-138 row.

**What it teaches:** a mapping has a strength as well as a direction. Record both.

## Exercising the plan: nothing to configure

| Layer | Reference | What it settles |
|---|---|---|
| CAF | D1.c, testing and exercising | Would the plan survive a bad day? |
| 05-138 | 4103 | Exercise response plans at least every 12 months, from real incidents and threats |
| Middle | 800-171 3.6.1 and 3.6.4, or CIS 17.7 | Incident handling and training, or routine exercises |
| Baseline | None | There's no setting for this |
| Evidence | Brief, attendance, findings, and what changed | Dated, with owners for the actions |

Two things here. The thread doesn't end in a setting, and it doesn't have to. A good part of 05-138 is about people and process, so the bottom layer is a procedure and a record. Don't invent a tool so that the table looks complete.

And look at the mapping. In Rev 3, 3.6.4 is incident response training. Testing is 3.6.3, which the MOD's mapping doesn't list for this control. I'd add it, and mark it as my addition.

**What it teaches:** check the mapping by reading both ends. It's somebody's judgement, and so is yours.

## Patching a machine that can't be patched

| Layer | Reference | What it settles |
|---|---|---|
| CAF | B4, system security | Are known holes closed? |
| 05-138 | 2405 | Patches assessed and applied to industry timelines |
| Middle | 800-171 3.14.1, or CIS 7.3 and 7.4 | Flaws fixed, automatically where possible |
| Baseline | Windows 11 laptops | Critical and high-risk updates within 14 days, as in Cyber Essentials |
| Baseline | A Windows XP machine tool | None. Exception 1 |
| Evidence | Patch report, and the exception record | 100 per cent of devices accounted for, not 100 per cent patched |

The thread splits. Most of the estate follows one path. One machine can't, so it follows another: its own network segment, one-way file transfer, no remote access, and a named person who has accepted what's left and will look at it again on a set date.

That exception hangs from the same 05-138 row as the laptops. It also touches 2418, which covers unsupported software. If it lived in a separate document called "known issues", an assessor would find it before you'd mentioned it.

Whether the compensating controls are enough is a different question. At Level 2, a partial score on one control can be survivable. At Level 3 it isn't, and no amount of tidy tracing changes that.

**What it teaches:** an exception is a branch of the thread, not a break in it.

## Eleven controls, side by side

The same method across all four objectives. The first ten apply at Level 2. The last, 3102, is Level 3 only.

| 05-138 control | CAF 3.1 | 800-171 Rev 3 | CIS v8.1 (mine) | Where it lands | Evidence |
|---|---|---|---|---|---|
| 1301 Automated asset inventory | A3 | 3.4.10 to 3.4.12 | 1.1 | Device management and discovery tooling | The tool, live, reconciled to the scope list |
| 2201 Multi-factor authentication | B2 | 3.5.3 | 6.3, 6.4, 6.5 | Identity provider: enforced for everyone, not offered | Enforcement policy, and a list of anyone exempt |
| 2203 Privileged users | B2.c | 3.1.1, 3.1.6 | 5.4 | Separate administrator accounts, reviewed | Account list, review minutes, activity logs |
| 2214 Failed logons | B2 | 3.1.8 | 4.10, in part | Lock after ten attempts or fewer, for 15 minutes or more | Policy export |
| 2405 Patching | B4 | 3.14.1 | 7.3, 7.4 | Update policy, 14 days for critical and high-risk | Monthly report, plus exceptions |
| 2408 Screen locking | B4 | 3.1.10 | 4.3 | Lock at 900 seconds or fewer | Policy export |
| 2418 Baseline configurations | B4 | 3.4.1 to 3.4.3, 3.16.2 | 4.1, 4.2 | The baselines themselves | Baseline list, deviations, drift report |
| 2505 Resilient backups | B5.c | 3.8.9, in part | 11.2 to 11.5 | Encrypted, isolated, restored on a schedule | Restore test record |
| 3103 Securing logs | C1.b | 3.3.8 | 8.9, 8.10, in part | Central log store, read-only, fixed retention | Access list, retention setting |
| 4103 Exercising | D1.c | 3.6.1, 3.6.4 | 17.7 | A yearly exercise | Report, with actions closed |
| 3102 Continuous monitoring | C1 | 3.3.1 to 3.3.3, 3.12.3 | 8.11, 13.1, 13.11 | Round-the-clock detection service | Coverage review, and alerts followed to an end |

Where the CAF column shows a principle rather than an outcome, the MOD's mapping leaves the cell empty and I've read it from the control number. "In part" is my judgement throughout.

Read along any row and you can talk to an assessor in 05-138, a US prime in NIST and a service provider in CIS, with one set of evidence behind all three.
