# Schematic

Read before drawing or generating a schematic, and before calling one done.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Pins: Check every pin of every generated symbol against the datasheet's pin figure](checks-and-resting-levels.md#pin-checks-and-netlist-walks)
- [Every host line needs a level of its own when the host is not there](checks-and-resting-levels.md#resting-levels-of-control-lines)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- A fuse (or PTC, or eFuse) on every input that can deliver more current than the board's copper and connectors survive: [power/inputs-and-mains.md](../power/inputs-and-mains.md#input-protection-and-mains)
- Two supplies, two blocking elements: [power/inputs-and-mains.md](../power/inputs-and-mains.md#input-protection-and-mains)
- Straps against an FPGA that is still configuring: [fast-digital/fast-digital.md](../fast-digital/fast-digital.md#straps-and-safe-idle-states)
- A control whose idle must be safe rests where an absent host leaves it: [fast-digital/fast-digital.md](../fast-digital/fast-digital.md#straps-and-safe-idle-states)
- Every op amp's supply range and input common-mode range against the rail it is on: [analog/accurate-analog.md](../analog/accurate-analog.md#op-amps-and-stability)
- Trace a two-supply ORing in BOTH directions, with each FET's gate written out: [power/inputs-and-mains.md](../power/inputs-and-mains.md#input-protection-and-mains)
- Let the board choose the swappable pins: river routing with late assignment: [routing/stackup-pours-and-fanout.md](../routing/stackup-pours-and-fanout.md#pin-order-swaps-and-crossings)
- Every footprint against the part that will stand on it, and none passed over: [verification/gates.md](../verification/gates.md#checks-no-board-ships-without)
- A generated symbol can be incomplete, and every existing check passes: [verification/writing-checks.md](../verification/writing-checks.md#gate-inputs-and-frames)
- For every line between two boards, write what each code means in every state, and check all states: [agent-ops/several-agents.md](../agent-ops/several-agents.md#several-agents-at-once)
- A signal between two boards is written as connector and pin, on each board's own page: [agent-ops/several-agents.md](../agent-ops/several-agents.md#several-agents-at-once)
- When one switch feeds two plugs, ask of each who closes it; say beside each pin of a plug whether the program uses it: [agent-ops/several-agents.md](../agent-ops/several-agents.md#several-agents-at-once)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [checks-and-resting-levels.md](checks-and-resting-levels.md) | Checks on the schematic: pins, netlist walks, resting levels | 25 | 24 KB (~6k tokens) | 2026-12-31 |
| [drawing-and-netlist.md](drawing-and-netlist.md) | The schematic as a drawing and as a netlist | 55 | 40 KB (~10k tokens) | 2027-01-01 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Checks on the schematic: pins, netlist walks, resting levels](checks-and-resting-levels.md)

**[Checks every schematic gets](checks-and-resting-levels.md#checks-every-schematic-gets)** (3 rules, newest 2026-12-30)

- The checks every schematic gets
- ERC passes a sheet from which parts are missing
- Check that every footprint named exists, at the time the sheet is drawn

**[Pin checks and netlist walks](checks-and-resting-levels.md#pin-checks-and-netlist-walks)** (13 rules, newest 2026-12-31)

- Pins: Check every pin of every generated symbol against the datasheet's pin figure
- Trace every path with a netlist walk (`trace_paths.py`): signal paths end to end, power from the input to every pin, every configuration and strap pin, every clock
- Play every state of the control lines on the netlist, from the processor's pin to what it switches
- A resistor put into a line takes it out of every check that walks nets: after a cure compare what each check looked at, not only its verdict
- List every I2C address by bus with a script
- Give each pin of a level shifter the direction that it is strapped to
- A filter drawn by hand is checked by its nets, not its picture
- Compare the drawn circuit with the circuit that was simulated: a check of the drawing against the model cannot see a fault that both share
- A line's name is not its meaning: list every part that a control line reaches in the netlist, then read the interface's sentence again
- Read every page of a BGA's ball map
- Mini-Circuits' AT224-1A case numbers its pins 1, 2, 3, 4, 6
- Tie a strap to the supply its limit is written against
- A mode pin can demand wiring as well as a level: check the two together

**[Resting levels of control lines](checks-and-resting-levels.md#resting-levels-of-control-lines)** (9 rules, newest 2026-12-31)

- Every host line needs a level of its own when the host is not there
- A line's resting level is a voltage to compute, not a pull resistor to count
- Work out a line's resting voltage with the pulls that no drawing shows: a processor in reset, a pin released, a neighbour plugged in and not configured
- Before a pull resistor is made stronger, look at everything the line drives and at whoever drives it
- An input without a resistor of its own rests where the processor's reset pull puts it, not where the program's pull-up would
- Put a pull-up on the driver's side of a series resistor, or work out the zero the receiver sees
- A pull-up on a wire that a chip's pad can pull down is divided against the pad's strongest pull-down: in reset, and for as long as its program leaves the pin alone
- A USB bridge's spare JTAG-side pins are modem outputs until a program changes the mode: wire a reset only to one that is an input in both
- Let a dead board and a missing cable both read "not ready" on the fault line

### [The schematic as a drawing and as a netlist](drawing-and-netlist.md)

**[Flow, sheets and wires](drawing-and-netlist.md#flow-sheets-and-wires)** (12 rules, newest 2026-12-29)

- Flow: Signals go left to right and power comes from the top
- No disappearing labels: A label that vanishes and reappears elsewhere is allowed only for power and ground
- Sheets: Jason almost never prints: a big sheet that keeps a long signal path and its parallel copies together beats several small ones, an
- Repeated blocks are identical pages or identical tiles, differing only in names, so paging through the PDF shows the pattern
- Net names: Sensible, especially on long runs and anything leaving a page
- No four-way junctions: Fix the ERC warnings that matter, refresh cached symbols, and save in KiCad 10's own format (`kicad-cli sch upgrade`) so opening t
- Redrawing a generated schematic with wires, the circuit unchanged
- A schematic drawn from a model can still be drawn by hand
- Finish a chip after wiring it, not before
- A root sheet as a block diagram follows the signal, and only signals are wires on it
- Draw a switch matrix's root sheet as its signal flow, from the plan that places the switches
- KiCad paints a sheet's filled shapes in an order of its own, and all lines after them

**[Symbols and IC drawing](drawing-and-netlist.md#symbols-and-ic-drawing)** (20 rules, newest 2026-12-30)

- Symbols the right way up
- Hierarchical and global arrows
- A sheet pin's name reads inside its sheet box
- A coaxial jack's pin faces the line
- Do not split ICs into many sub-symbols
- Decoupling: One capacitor per supply pin, drawn at that pin, never bunched off to the side
- Generated symbols: every pin on the 1.27 mm grid
- A box symbol's rows are not centred on its anchor
- Vertical chokes on adjacent output pins need 15 mm of row pitch
- A root sheet's wiring columns must stay clear of the sheet boxes, and the sheets' pin rows must not share a y with another sheet's pin rows that the same wires cross
- Adding the pins a symbol lacked must not widen it
- The generic schematic block
- A large board's sheets can be laid out from the netlist
- A single-cell tile's schematic block is small
- A schematic joined by names needs one cell per part
- When the schematic is a drawn view of a model, compare the two after every drawing change
- Take a pin's direction from the side of the symbol it was put on, not from its position
- Render every sheet and look at it at a readable zoom before showing it to anyone
- A box symbol's corner is where its texts collide
- A label whose foot stands where two wires cross joins the two nets

**[Notes, labels and text overlap](drawing-and-netlist.md#notes-labels-and-text-overlap)** (23 rules, newest 2027-01-01)

- Notes at the node
- Why boxes: Explain why a part was chosen ("74LVC1GU04: U = unbuffered; LVC = 5.5 V tolerant at 3.3 V"), and when to fit each jumper ("50 Ω: f
- Frame each section, and give each colour of box one meaning
- A box states a fact that no netlist check tests: have a reader who did not write it hold each one against its source
- Limits at every connector
- Labels in a row stand alike
- Nothing overlaps anything: No text, reference or value overlaps a symbol, wire, box or other text, and everything stays inside the page border
- Every IC's box opens with what the part is
- Comments must not go stale
- Never name a node after a part that exists
- Make the schematic checker say which line drew the wire
- Every wire states what is on it
- Place, then check, then look
- A shunt hanging down from the upper of two stacked rows runs through the lower row
- A net that leaves its tile needs a board-wide name
- Check the checker's text geometry
- pdftotext's word box is about 2.6 times the font's size
- Hold every comment against the netlist, the board and the README before the order
- A mirrored symbol has its left pins on the right
- Keep the symbols' IDs in a file (reference to UUID) before redrawing a sheet
- Record a label's text where KiCad draws it, in every direction
- Do not round a label's place to the grid
- The overlap check catches wide symbols
<!-- index:end -->
