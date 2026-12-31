# Planning

Read before the schematic: when writing the plan, choosing the architecture, or about to commit to a part.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [When a part's real price or lead time moves the board's cost by a large factor, stop and ask,](before-the-schematic.md#budgets-estimates-and-prices)
- [Read the data sheet of every chosen part before designing its block, and expect it to change the choice](before-the-schematic.md#reading-every-data-sheet)
- [What the data sheets caught while the last eleven blocks were written](before-the-schematic.md#reading-every-data-sheet)
- [Never route flight-critical wiring through a payload board](before-the-schematic.md#payload-safety-and-radio-silence)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Datasheets go in `datasheets/`, gitignored for copyright: [parts/sourcing-and-choosing.md](../parts/sourcing-and-choosing.md#data-sheets)
- Remote first: anything a jumper, a DNP option or a re-cabling would set, set it from software instead: [bringup/design-for-bringup.md](../bringup/design-for-bringup.md#design-for-test-and-remote-control)
- A mezzanine module is designed against the carriers on the shelf, not against the standard: [standards/interface-standards.md](../standards/interface-standards.md#fmc-modules-and-their-carriers)
- Run the parts survey before the plan names parts: [parts/sourcing-and-choosing.md](../parts/sourcing-and-choosing.md#jlcpcb-stock-and-search)
- An eFuse with an output clamp is "not recommended" for joining two supplies: [power/inputs-and-mains.md](../power/inputs-and-mains.md#input-protection-and-mains)
- Work out the board's mean temperature as soon as the power budget exists: [power/power.md](../power/power.md#heated-zones-and-board-temperature)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [before-the-schematic.md](before-the-schematic.md) | Before the schematic | 54 | 34 KB (~9k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Before the schematic](before-the-schematic.md)

**[Questions before each block](before-the-schematic.md#questions-before-each-block)** (1 rule, newest 2026-12-31)

- Think five steps ahead

**[Writing a plan](before-the-schematic.md#writing-a-plan)** (14 rules, newest 2026-12-30)

- "Copy it from the other board" cites that board's schematic, not a description of it
- Every number in a plan has its row, or it is not in the plan
- When a term is the same in every option, say so first
- A research agent's facts go into the repository as a document with its sources, the same hour, each marked with how far it was checked
- A schematic published as a PDF with outlined text can still be read in full: render it, tile it, and have agents transcribe it under a printed-or-inferred rule
- Find the licence before committing anything made from another person's design; a published PDF with no licence gives no permission to copy, and a sheet-by-sheet transc...
- Cut a system into boards only where no fast signal crosses, and give each cut its reason in the plan
- Say what replaces a thing in the same line that drops it
- "None found" after one search is a count, not a finding: search for the products that contain the block
- Ask how hard a date is before planning round it
- Rate each idea by the hours a person must spend at the bench to make it work, beside its cost and its odds
- When a design follows a published one, mark every number and part class that came from it, and ask of each what the requirement alone would have chosen
- Write the firmware against a simulated board before the schematic is drawn: it reviews the circuit
- Give an option a place of its own

**[Reading every data sheet](before-the-schematic.md#reading-every-data-sheet)** (12 rules, newest 2026-12-30)

- Read the data sheet of every chosen part before designing its block, and expect it to change the choice
- A part remembered is a part not read
- A pin table and an evaluation-board table can disagree; the pin table, the theory of operation and a built board outvote the eval table
- Look for a data sheet in the sibling boards' folders before the web, and search their logs for the part
- Before the schematic, put the driver's output table beside the receiver's input table for every pair of parts, in a script
- A data sheet whose pages are pictures answers no text search: look at its pages before writing "not given"
- Check every page number you cite against the page
- Ask of each function of a chip whether it still works on the backup supply
- A diode "or" from a coin cell leaks through the diode that does not conduct: add its reverse current to the backup budget, hot
- Read a circuit's topology from the drawing, never from the text that comes out of the PDF
- When a script pulls one rating out of many data sheets, let it list the sheets that gave nothing
- A chip whose full data sheet is secret may be described completely by its neighbours

**[Parts the board plugs into](before-the-schematic.md#parts-the-board-plugs-into)** (3 rules, newest 2026-12-30)

- Decode the off-board part's order code before trusting "a 10k linear track"
- A bought board's "USB-C" may be power and a serial console only: read its schematic before planning a data link over it
- Open the schematic of a bought module up to its jack, and compare the most that each jack can give with the most that the other side bears

**[Budgets, estimates and prices](before-the-schematic.md#budgets-estimates-and-prices)** (12 rules, newest 2026-12-30)

- Count the microcontroller's free pins before promising a feature; put telemetry on I2C
- An error budget lists the terms that are not electronics
- State a shortfall in the unit that the user feels
- Check the price before building on the part
- When a part's real price or lead time moves the board's cost by a large factor, stop and ask,
- Simulate the cheaper neighbours too
- A mask is a requirement only if it is derived
- Calibrate a timing tool against one bench figure on the same family before quoting it
- Time a reloadable table as a table
- An estimate given to the user is a file with each piece's source
- Mass can be estimated from the netlist
- A safety figure that was derived is computed again when its inputs are solved

**[Payload safety and radio silence](before-the-schematic.md#payload-safety-and-radio-silence)** (9 rules, newest 2026-12-29)

- List everything else on the airframe that transmits, against the payload's band
- In a band shared with Wi-Fi, put a number on the other users before choosing where to fly
- What is strong enough to spoil an FMCW image is strong enough to be seen in the sweep; take it out, and never leave the hole
- Never route flight-critical wiring through a payload board
- Near radio telescopes, nothing radiates without an explicit command
- A second band means reading its rules from the text again: the list of emissions changes with the band
- An instrument with a return date puts what only it can measure first, and that is usually the cheap passive hardware
- Before taking a part on a risk, put the risk in the system's own units and look for a sibling on the same pads
- A power amplifier's headline figures have a duty cycle: find the row for yours, and plan at that row

**[Boards for an optics lab](before-the-schematic.md#boards-for-an-optics-lab)** (2 rules, newest 2026-11-25)

- Every LED can be turned off
- A station that must agree in time with others takes the lab's reference in

**[Product names and trademarks](before-the-schematic.md#product-names-and-trademarks)** (1 rule)

- Check a product name against trademark rules, not just search results
<!-- index:end -->
