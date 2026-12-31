> **Unofficial. Not MOD or IASME endorsed.** All examples are notional.

# Chapter 8: The product needs a thread too, or a clean kitchen doesn't make the food safe

A supplier holds DCC Level 3. Its policies are tidy, its staff are vetted and its monitoring runs round the clock. It delivers a software update for a vehicle system. The update has a hard-coded maintenance password, published in the user manual.

Nothing in the certificate was wrong. The certificate was about the supplier. The password was about the product.

A restaurant's five-star hygiene rating tells you a great deal about the restaurant. It tells you nothing about whether tonight's special contains peanuts. For that, you ask about the dish.

## Two strands

| | Supplier assurance | Solution security |
|---|---|---|
| The question | Is the organisation trustworthy? | Is the thing delivered secure? |
| The thread starts at | The DCC level in the contract | The threats to the thing itself |
| The thread ends at | A setting or a record | A test result |
| How often | Every three years, attested annually | Every release, every change |
| Who owns it | Security lead | Chief engineer or design authority, with security |

The MOD agrees that these are separate. Its [Cyber Security Model guidance](https://www.gov.uk/guidance/cyber-security-model) says products and systems may carry further requirements on top of the organisational ones. (Established.)

They get blurred because DCC is the only certificate in the room, so it's asked questions it was never built to answer. "We hold DCC Level 2 and follow Secure by Design" answers the first question. The second half answers nothing.

## The same method, a different start

Everything so far still works. The layers are the same and so are the lists. What changes is the top.

For the organisation, the requirement is handed to you: it's a row in 05-138. For the product, you have to write it, and it needs a parent.

| Step | Example |
|---|---|
| Threat | Someone installs altered firmware on a unit in the field |
| Requirement | The unit refuses firmware that isn't signed by us |
| 05-138 control it extends | 2425, integrity verification |
| Design decision | Signature checked at boot, key held in hardware |
| Test | An altered image is rejected, on every release |
| Evidence | The test report, filed with the release |

(The example is mine.) Notice that 2425 only applies to your organisation at Level 3. The product can need it whatever level you hold. Here the 05-138 number is a common language, not a claim that DCC has checked the product.

Start from the threat and you'll have a short list with a reason beside each line. Start from a catalogue and you'll have the last chapter again.

If the requirements are hard to pin down, SABSA has a tool for it. Its Business Attributes Profile, described in the same [white paper](https://sabsa.org/white-paper-requests/) as two-way traceability, turns what the business cares about into named attributes with measures and targets. (Established.) I think it's more useful here than for DCC, because here nobody has written the requirements for you. Borrow the idea for the product, and trace from there.

## Where the strands touch

List the systems both depend on: build servers, code repositories, signing keys, support tools. They sit inside your DCC scope, and they decide whether the product can be trusted. DCC will ask whether the build server is patched. It won't ask who can sign a release.

Then keep the evidence in its lane. "Our staff are trained" doesn't show that the product is secure. "We patch our laptops in 14 days" doesn't show that the delivered system can be patched at all.

On the MOD side this strand runs through Secure by Design, and the [companion book](https://framey666.github.io/sbd-minus-smoke-and-mirrors/) covers it properly.

**More in the full book:** [two strands](https://framey666.github.io/DCC-Field-Guide/18-two-strands/).
