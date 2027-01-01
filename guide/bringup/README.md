# Bring-up

Read `design-for-bringup.md` while the schematic is still open, because it changes what goes on the board; read `bring-up-plans.md` when you write the plan and its table of tests, before the order; read `at-the-bench.md` before the board is powered.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Remote first: anything a jumper, a DNP option or a re-cabling would set, set it from software instead](design-for-bringup.md#design-for-test-and-remote-control)
- [Every test point is an MMCX jack; U.FL only where there really is no room for MMCX](design-for-bringup.md#test-points-and-monitor-taps)
- [Bring the board up on a PC before it has power](design-for-bringup.md#the-simulated-bench)
- [Say first, and plainly, when an output is about to come back on](at-the-bench.md#bring-up-in-visits)
- [Working each block's expected numbers out of its netlist is a design review; do it before the order](bring-up-plans.md#the-table-of-tests)
- [Write rework as "remove the whole part, wire to ONE named pad", never "lift one end"](at-the-bench.md#hand-assembly-and-rework)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Header pins: Every pin is labelled next to itself: the top row's labels above it, the bottom row's below: [silkscreen/silkscreen.md](../silkscreen/silkscreen.md#header-pin-labels)
- Leave rework room on rev A: [rf/lines-launches-and-layout.md](../rf/lines-launches-and-layout.md#laying-out-the-rf-chain)
- Inverting one arm of a quadrature receiver is a mirror, not a rotation: re-derive every loop sign after it: [rf/parts-filters-and-links.md](../rf/parts-filters-and-links.md#synthesizers-and-lo-outputs)
- Budget the bench input from the supply's terminals to the rail, at full load: [power/inputs-and-mains.md](../power/inputs-and-mains.md#input-protection-and-mains)
- Test pads belong beside their sources: [placement/placement.md](../placement/placement.md#placing-for-routability)
- Ask of every protection what it reads when its own supply is gone, and trip every threshold once on every board: [power/fuses-and-limits.md](../power/fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- A slow-start capacitor between a high-side switch's output and its gate turns the switch on when a live plug goes in: [power/fuses-and-limits.md](../power/fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- After a stop, ask what still flows, and measure it: [power/fuses-and-limits.md](../power/fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- Check that the console's text comes out where the plug is: [firmware/links-and-running-boards.md](../firmware/links-and-running-boards.md#links-clocks-and-boards-that-run)
- Without a signal an amplifier can get hotter than with one: [rf/amplifiers-and-filters.md](../rf/amplifiers-and-filters.md#amplifiers-output-match-stability-and-heat)
- A limit that protects a part is computed for the worst part that is still good, and the figure says which part it is for: [power/fuses-and-limits.md](../power/fuses-and-limits.md#limits-beside-limits)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [at-the-bench.md](at-the-bench.md) | At the bench | 46 | 26 KB (~6k tokens) | 2026-12-31 |
| [bring-up-plans.md](bring-up-plans.md) | Bring-up plans and the table of tests | 31 | 34 KB (~9k tokens) | 2026-12-31 |
| [design-for-bringup.md](design-for-bringup.md) | Designing a board to be brought up | 26 | 27 KB (~7k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [At the bench](at-the-bench.md)

**[Bring-up in visits](at-the-bench.md#bring-up-in-visits)** (11 rules, newest 2026-12-26)

- A hand on a probe gets a beep, not a prompt
- Say where the bring-up stands in a file the tool rewrites
- Park the board between steps
- When a step fails, compare bytes, and distrust the message
- What a data sheet leaves open is written down at the bench, not passed or failed; and the simulators should differ on it
- Plan every hand measurement for a meter too, and for the board's parked state
- Say first, and plainly, when an output is about to come back on
- Cut a bring-up into visits
- A switch the student flips is a visit; order the visits so each changes one slider, and end where you began
- A bring-up plan's visits depend on other boards' bring-ups: let them wait, not block
- Stopping the ssh on your side does not stop the program on the board

**[The person at the bench](at-the-bench.md#the-person-at-the-bench)** (5 rules, newest 2026-11-16)

- The supply's display can prompt the person
- Find out what is plugged in; do not assume it
- The person at the bench does not see the script's prompts; the agent does
- A rule that ends a probe walk early must not fire on the first odd reading
- A photo cannot show whether a header has a shunt on it

**[Instruments and measurement technique](at-the-bench.md#instruments-and-measurement-technique)** (25 rules, newest 2026-12-31)

- A motor's ohmmeter reading is high
- Before calling a dip the chain's response, check that it follows a knob in the path
- Step each channel with the others at rest, then again with them moving
- Try a new bench source as an aggressor before trusting it as a channel
- Bench instruments are scriptable
- A scope channel's input impedance is part of every probe measurement
- Stop a bench loop with a flag, never with an exception raised mid-query, and test the stop
- On a byte-stream instrument link, a read given up must be resynchronised with a marker
- When a link seems slow, capture the bus before tuning the adapter
- SCPI: after `;` a header without a leading `:` stays in the last command's subsystem
- When an instrument locks up, swap the instrument before suspecting your board
- Before calling an instrument hung, ask the bus who is there
- At bring-up, separate the paths before interpreting a shape
- Levels at the bench: quote volts into 50 ohm, and divide by a thru
- A bring-up tool touches only the instruments it was given
- Loads and source resistances a program can switch, with nobody there
- A bench supply's current readback is not a measurement at 4 mA until it is zeroed
- The bring-up tool reads the geometry of the revision on the bench, not of the newest design
- A shared bench needs a record of who holds what
- A board with switching regulators draws less current as its input rises
- The first USB plug-in tells a silent device from a broken one
- Before a run of hours, write down how many errors chance alone will give, or the first one will look like a fault
- Two counters read one after the other over a console are not read at the same moment
- A check deletes its old result file before it starts
- One reading in a hundred is wrong: measure the distances between the wrong ones before suspecting the chip

**[Hand assembly and rework](at-the-bench.md#hand-assembly-and-rework)** (5 rules, newest 2026-12-24)

- Symmetric connectors need a check, not just a mark
- Prove a hand-soldered connector's joint from the connector's side
- An orientation check must work without markings nobody has seen
- Check what an assembly order traps before saying a jig is optional, or required
- Write rework as "remove the whole part, wire to ONE named pad", never "lift one end"

### [Bring-up plans and the table of tests](bring-up-plans.md)

**[Bring-up plans and documents](bring-up-plans.md#bring-up-plans-and-documents)** (22 rules, newest 2026-12-31)

- Before the step that joins two boards of one kind, ask what must differ between them
- A bring-up plan belongs to one netlist: when the netlist changes, walk every step again on the new one
- A picture beside every place a bring-up step names
- Read the DNP flag before saying what is fitted
- Bring-up order in a `HANDBOOK.md`: current-limited bench supply first, then each rail, then the programmer, then the first firmware, then the int
- Every step gives the supply's current limit, one with which a good board starts, and says when it changes
- Calibrate a protection before the first step that relies on it
- A test of a protection must fail when the protection is missing: ask what else would light the same lamp
- Say exactly what to buy and what plugs where
- A bring-up plan is a table from the dead-on-arrival list to the stage that retires each risk
- List what a power cycle takes away, and give the software one command that puts it back with the cables in
- Two boards that both stamp and send can measure each other: cross two equal cables and take half the difference
- A test between two boards must first prove that the cables cross
- Let a fresh reader walk the bring-up plan with a perfect board in mind, reading what each program really does, before the boards exist
- Write a bring-up plan as data, with what each step puts on the bench, takes off and reads, and let a script walk it
- For each thing that a step reads, write what must be true before it can be read
- A path that is too fast for the bench can time itself
- Merge the test lists of a system's boards into one plan while the boards are being drawn
- Every "expect" has a number, or the words "no figure, write it down"
- A step's limit is for the quantity that the instrument or the command prints
- A heat test names what makes the heat, and its limit is for the load that is really there
- A safety rule stands in the step and not only on the front page

**[The table of tests](bring-up-plans.md#the-table-of-tests)** (9 rules, newest 2026-12-31)

- One table of tests, read by everything
- Give every jack its limits as data, beside the table of tests
- Working each block's expected numbers out of its netlist is a design review; do it before the order
- Before ordering, record silence on a board that already has the chip you doubt
- Put the bench's own test signal through the filters on paper first
- Every connector gets a test before the order, not a line saying "later gateware"
- A test runs where its part is in specification, and the plan names the supply it runs from
- A receiver cannot count what it never heard: in a test of losses the listener starts first, and the sender's count decides
- Step one channel at a time, with the other at rest, as well as both together

### [Designing a board to be brought up](design-for-bringup.md)

**[Design for test and remote control](design-for-bringup.md#design-for-test-and-remote-control)** (12 rules, newest 2026-12-31)

- Remote first: anything a jumper, a DNP option or a re-cabling would set, set it from software instead
- Rails at a glance
- Give the board a way to see itself
- Let the firmware read its own rails
- Two of your own boards are each other's test fixture: give the firmware a raw mode
- Count the visits at design time, and design them away
- A board with converters should test itself through a few cables, and in the next revision through none
- A board that its USB cable also powers cannot be power-cycled from the PC
- Test the power-up with real power-ups, by the dozen, and with a memory pattern that changes from one to the next
- For the meter, give a series resistor whose drop is a lesson a loop at each end
- A board can measure its own analog chain, and found the slewing stage that way
- Prove the pad in the cable before you take a termination off

**[Test points and monitor taps](design-for-bringup.md#test-points-and-monitor-taps)** (5 rules, newest 2026-12-28)

- Plug in; don't solder or hold
- A monitor tap's series resistor is its divider and its load
- Every test point is an MMCX jack; U.FL only where there really is no room for MMCX
- Tap the node nothing else reaches
- A power limit that belongs to one board is a register with a key, and safe after every reset

**[The simulated bench](design-for-bringup.md#the-simulated-bench)** (9 rules, newest 2026-12-31)

- Bring the board up on a PC before it has power
- The first bugs a board finds are in the code no simulator runs
- Rehearse the whole bring-up on a simulated bench before a board is touched
- Run the bench procedures against the RTL, live
- Play the plan's own calls through the driver into the RTL
- Tooling: (op-amp board bring-up plan, 2026-11-15) - A Python signal handler that raises does nothing while a ctypes library (ngspice) holds
- Write the first real use of the thing as a page of commands, before the boards are ordered, and look for the command behind every sentence that says "the firmware does"
- Two clocks that name the same second differently are held against each other by the data, not by a header
- Build the pretend board from the circuit's own model, not from the program that will talk to it
<!-- index:end -->
