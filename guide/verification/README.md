# Verification

Read on every board. `gates.md` is the list every build runs, opening with the checks no board ships without; `writing-checks.md` is how to write a check that can fail; `planted-faults.md` is how to show that it does; `pin-audit-and-circuit-rules.md` holds pin audits, the rules on a circuit model and the rail resistance tool.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Why these checks are scripts: ECP5-2ADC-2DAC rev A went to JLCPCB with its USB port dead, after the author's pin audit and five LLM reviews had passed it](gates.md#checks-no-board-ships-without)
- [Every power pin of every IC, by voltage](gates.md#checks-no-board-ships-without)
- [Every pair's polarity, connector to chip](gates.md#checks-no-board-ships-without)
- [Every connector that follows a standard, against the standard's drawing, from the placed pads](gates.md#checks-no-board-ships-without)
- [Every footprint against the part that will stand on it, and none passed over](gates.md#checks-no-board-ships-without)
- [A gate carried over from another project must be run once here before anyone cites it](gates.md#gates-that-had-never-run)
- [A check that measures nothing must fail, not pass](writing-checks.md#checks-that-can-fail)
- [Every gate's exit status is part of the gate](writing-checks.md#checks-that-can-fail)
- [Every check rev A had asked whether things were connected and correctly sized; none asked what they did together](writing-checks.md#checks-that-can-fail)
- [A check that compares numbers must fail on NaN, and on a part outside its model](writing-checks.md#checks-that-can-fail)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- What the op-amp's own round-1 review found: [reviews/design-reviews.md](../reviews/outside-review-rounds.md#outside-review-rounds)
- Check footprints at 1:1: [mechanical/mechanical.md](../mechanical/mechanical.md#connector-drawings-and-footprints)
- A pour can fill in pieces that every connectivity check calls whole: [kicad/kicad.md](../kicad/kicad.md#drc-connectivity-and-net-classes)
- A PDN model that finds each pad's ground via by distance hides island ground pads: [simulation/power-and-thermal-models.md](../simulation/power-and-thermal-models.md#power-integrity-and-dc-drop-models)
- A router can leave two vias of one net with their holes overlapping: [routing/cleanup-and-checks.md](../routing/cleanup-and-checks.md#tidy-passes-after-routing)
- Check the RF launches in the plotted gerbers, not in the board's settings: [rf/launches-and-taps.md](../rf/launches-and-taps.md#rf-connector-launches)
- Trace every path by hand before an order: [reviews/design-reviews.md](../reviews/design-reviews.md#authors-own-review)
- Working each block's expected numbers out of its netlist is a design review; do it before the order: [bringup/bring-up-plans.md](../bringup/bring-up-plans.md#the-table-of-tests)
- A pad and a via of the same net are invisible to DRC, and solder still drains into the via: [routing/stackup-pours-and-fanout.md](../routing/stackup-pours-and-fanout.md#fine-pitch-fan-out)
- Check the checker's text geometry: [schematic/drawing-and-netlist.md](../schematic/drawing-and-netlist.md#notes-labels-and-text-overlap)
- Measure how far every passive stands from the pin it serves, on every build, and gate on it: [placement/placement.md](../placement/placement.md#passives-at-their-pins)
- Play every state of the control lines on the netlist, from the processor's pin to what it switches: [schematic/checks-and-resting-levels.md](../schematic/checks-and-resting-levels.md#pin-checks-and-netlist-walks)
- Compare the drawn circuit with the circuit that was simulated: [schematic/checks-and-resting-levels.md](../schematic/checks-and-resting-levels.md#pin-checks-and-netlist-walks)
- Do not exempt reset from a safety property: [firmware/host-tests.md](../firmware/host-tests.md#proofs-and-exact-comparisons-for-gateware)
- A design-rule check cannot see an open port: [kicad/kicad.md](../kicad/kicad.md#drc-connectivity-and-net-classes)
- A test draws its random numbers from one seed; when a check fails now and then, work out how often before you blame the load: [firmware/time-load-and-chance.md](../firmware/time-load-and-chance.md#tests-in-simulated-time)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [gates.md](gates.md) | The gates every build runs | 60 | 30 KB (~8k tokens) | 2026-12-31 |
| [pin-audit-and-circuit-rules.md](pin-audit-and-circuit-rules.md) | Pin audits, electrical rules and the rail resistance tool | 23 | 12 KB (~3k tokens) | 2026-12-30 |
| [planted-faults.md](planted-faults.md) | Planted faults | 15 | 15 KB (~4k tokens) | 2026-12-31 |
| [writing-checks.md](writing-checks.md) | Writing checks that can fail | 59 | 45 KB (~11k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [The gates every build runs](gates.md)

**[Checks no board ships without](gates.md#checks-no-board-ships-without)** (8 rules, newest 2026-12-30)

- Every power pin of every IC, by voltage
- Every pair's polarity, connector to chip
- Every connector that follows a standard, against the standard's drawing, from the placed pads
- Every footprint against the part that will stand on it, and none passed over
- How: check the board as built, with every DNP part off
- Why: an option that is harmless today gets fitted later by someone who trusts the schematic
- Tool: `tools/pin_audit/pin_audit.py` does this
- DRC: At least as strict as JLCPCB's rules for the chosen stackup, at every severity, 0 errors, with schematic parity

**[The numbered gates, 1 to 33](gates.md#the-numbered-gates-1-to-33)** (36 rules, newest 2026-12-30)

- ERC clean (the warnings understood), with the netlist exported
- Every symbol pin checked against the datasheet figure, and these two checks run as scripts that fail the build ("Checks no board s
- A path trace of every signal, power rail, clock and strap
- No overlaps on schematic sheets, checked in code, by pdftotext -bbox on the exported PDF, and by eye on the PDF
- DRC at least as strict as the fab's
- Pads where KiCad puts them
- Silkscreen: - no overlaps
- Parts: - every SMD part with an LCSC code
- CPL native plus JLC-corrected, with PLACEMENT_CHECKS.txt
- The revision and date on the silkscreen match the source of truth
- Every rail's width measured by net from the shipped file against the rule
- hand_solder_bom.csv empty
- From the netlist (Rosenberg, §4)
- The design equations asserted against the netlist's values (guide/schematic/, "Values")
- Fiducials and layer markers present
- Copper balance (each layer's copper fraction, by quadrant) and current capacity
- The upload-readiness pass (ECP5 P31: "is there anything that might block a successful run if I uploaded the board now?"), read from the release, not from me
- Every silkscreen text against the unit and region boxes
- Every clock net's routed length and via count against the previous revision
- Every net class binds the nets it was written for
- Every exposed pad's and tab's via count against its datasheet's land pattern
- Every RF launch measured in the plotted gerbers
- Every PDF and image fills its page
- Every RF net's routed length against the shortest tree through its pads
- Every RF path simulated as laid out
- Every RF matching, shunt, bypass and bias part's track to the pad it serves
- Every RF shunt part's and RF bypass capacitor's ground
- Every bias choke and every ferrite into an RF rail
- Every supply plane island: which RF chains it serves
- Stitching measured on the filled pours
- The isolation budget: each transmitter-to-receiver path estimated in dB, written beside the receiver's dynamic range and its attenuator's range, and mea
- Every RF line segment measured on the filled board
- Every accurate analog net
- The plotted copper laid over the copper that was simulated
- Open every copper neck under 0.1 mm and join the nets again
- Every pad on an RF net as a capacitor

**[After a change that should change nothing](gates.md#after-a-change-that-should-change-nothing)** (2 rules, newest 2026-12-31)

- Prove that a redrawn schematic is the same circuit, and that the fab files draw the same board
- With a new option switched off every earlier result is the same, byte for byte: run them all and compare

**[Gates added on DroneChirp](gates.md#gates-added-on-dronechirp)** (8 rules, newest 2026-12-30)

- Never loosen a firmware test's bound to make it pass
- The placement gate on the planned copper, before any routing campaign
- The reference under every inner-layer RF line
- Ground vias at fast vias
- Antipad counts per build
- DC drop on the extracted copper,
- Pair skew by delay,
- The two boards' shared files and harness

**[Gates that had never run](gates.md#gates-that-had-never-run)** (6 rules, newest 2026-12-24)

- A gate carried over from another project must be run once here before anyone cites it
- A gate's default input is the released board
- A report kept in git is evidence only for the board it was made from
- A gate that reads a simulation's load table must read the right revision's
- A test that wires parts into the model must use references no real part will take, and every gate must be in the one release run
- A test that passes when its subject is missing is no test

### [Pin audits, electrical rules and the rail resistance tool](pin-audit-and-circuit-rules.md)

**[Pin audit against the distributor](pin-audit-and-circuit-rules.md#pin-audit-against-the-distributor)** (7 rules, newest 2026-11-25)

- Compare every symbol's pins with the distributor's drawing
- Keep the polarised two-pin parts in the pin-name check
- EasyEDA's `c_spicepin` is the SPICE order, not always the printed pin number
- A second witness for a part's pins need not be a second transcription
- JLCPCB's symbol server refuses automated requests
- What the second witness found
- Check every copper pad on the PCB for a net,

**[Electrical rules on a circuit model](pin-audit-and-circuit-rules.md#electrical-rules-on-a-circuit-model)** (13 rules, newest 2026-12-30)

- A pin held only by resistors is a level nobody drives, so somebody must compute it
- A rule that fails correct circuits will be switched off, so make it right
- Run every electrical rule on every pin in every power state, and name the states
- Test the rules with faults wired in on purpose
- A split-supply part's ranges are across two pins
- A parts list checked against itself passes whatever it says
- Outputs that share a line with their own selects are not two drivers
- A supply-state check must model what the other board drives, and the milliseconds in which this board's own supply is still rising
- Give the model a state for each moment of power-up: "3.3 V is up and the supplies it switches on are not yet",
- Before a design gets its first 0 ohm link or not-fitted option, run the whole build on one
- A check that remembers what it has seen must remember all that it compares
- A planted copy differs from the original in its fault alone, its file name too, and the test asks for that fault's own message
- When a gate's limit is lowered for one region, another gate must ask there what the first no longer asks

**[Rail resistance tool](pin-audit-and-circuit-rules.md#rail-resistance-tool)** (3 rules, newest 2026-12-23)

- A copper graph's T-junction test: the copper's overlap, not the end point inside the other track
- A rail resistance tool that makes one node of a net's whole pour on a layer shorts its islands together
- DRC's `connection_width` says a neck is thin, not whether anything needs it

### [Planted faults](planted-faults.md)

**[Faults planted on purpose](planted-faults.md#faults-planted-on-purpose)** (15 rules, newest 2026-12-31)

- A planted fault counts as found only if the unplanted run is clean
- Run a new check on the old board first: it must find the known fault with the known number
- Let a planted fault name every check that may rightly see it, and say why in a comment
- Prove every release gate can fail, and tie the proof to the checker's own md5
- Plant a wrong value as well as a wrong wire: a check that compares two descriptions of the circuit cannot see what only a data sheet knows
- A planted via can lose its net before the check sees it: read the plant back after loading
- Plant faults in the circuit model itself and count what its own check sees: what the model takes on trust, it cannot find wrong
- Mutation-test the checkers: Plant faults: swap a P/N pair through a termination, put a SAW or multi-pin part in a path, route a path through a DNP part
- Take each cure out once, and watch its test turn red
- After a round of cures plant all the faults again, not only the new ones
- A planted fault that survives is a finding: learn why before you change the fault or the check
- Give the test of a rule a way to break the rule
- Make each forbidden value the only thing wrong with its test case
- A sweep that never fails shows nothing: go on until it breaks
- A new test's first differences are usually the test's own

### [Writing checks that can fail](writing-checks.md)

**[Checks that can fail](writing-checks.md#checks-that-can-fail)** (54 rules, newest 2026-12-31)

- When a check leaves out "the part's own nets", ask those separately
- Exempt by size or by role, never by reference letter
- A check that picks its objects by a size prints how many it took: the ones that matter may lie just outside
- Read the list of exceptions as a list of suspects, and fail on an entry that nothing needs
- Compare two descriptions of one thing in both directions
- A check must not take its frame from where the generator took its own
- A test does not take its limit from the constant that it checks, nor its input from the register that it tests
- Measure the width and the gap of every controlled-impedance line on the finished board against the stack-up's own table; design rules only know a minimum
- A check that skips itself when its tool is missing has never run on that machine
- Where an input has two states, run both before the second one arrives
- A check that passes because of what ran before it proves nothing
- When a check skips a fault class because a later step mends it, prove that on the finished board
- A check that passes over an item must name it and fail, or carry one written reason for it
- Every check rev A had asked whether things were connected and correctly sized; none asked what they did together
- A tool that walks copper takes its layers from the stack's own file, and a net it cannot walk is an error
- A new gate's limit set so that today's board passes is a gate that has measured nothing
- When a check is loosened for one kind of object, loosen it for that kind only
- A release script that prints each gate's last lines hides every line before them
- A tool that walks copper needs every way two things can be joined, and a count of what it could not reach
- When a tool fails to reach something DRC says is joined, make it say where the island ends
- Every gate's exit status is part of the gate
- Turn each of the last board's bench findings into a gate on the routed copper, not a line in the notes
- A check that compares numbers must fail on NaN, and on a part outside its model
- A search that returns the first point of its own window has found nothing: let it stop there, before any results are compared
- A count the notes promise must be counted again on the routed board, by the release gate
- A current path the model does not carry is a path no gate checks
- A check that measures nothing must fail, not pass
- Net names come in two forms,
- "Every jack can reach every jack" does not check a switch matrix: compare every throw with the firmware's table
- A step that only prints its numbers is not a check
- An input that floats only in some states passes every netlist check
- Processes that share a cache file must write it whole or not at all
- Before two variants of one test run side by side, give each its own build files, and check that the two builds differ
- A check that needs the board in another form exports it itself, every time
- A release is stale when its scripts have changed, not only when its board has
- A step that installs a checked copy refuses when the sources have changed since the copy was made
- `hasattr(x, "Name") else False` round a tool's API turns a check off without a word when the name changes
- A table of names inside a check is itself checked: a key that matches nothing fails
- A solder-mask check measures two distances, and the second one against every piece of copper, pours included
- Start a simulated board as a person does: cold, and at once. Make its readings as late and as few as the chip's
- Judge each land of a pad number by itself
- Ask of every gate what it skipped, before what it found
- The distance to an empty shape is NaN, and NaN compares false both ways
- Judge the file that is sent with a reader that shares nothing with its writer
- Walk the gates again when the design is thought finished, and on the plotted files
- A check that finds its parts by a list of names must stop at a name it does not know
- A rule that one board's check learned belongs in the model that its sister boards share, and it stops at a part it does not know
- One command runs every gate, and fails on a check that nobody runs
- A reader and its test made by one hand share that hand's misunderstanding: take the pattern from the source once, and count losses against what was asked for
- Profile a slow gate before splitting it, and hold the fast one to the old one's text
- A result file names what it was made from, and a build refuses one that is not of today's inputs
- A sentence about a check is copied from its output at that moment, and each sentence "the bench does X" is looked up in the bench
- A check prints the limits that it used and the worst value that it measured, beside "nothing found"
- A check that looks for a sentence falls silent when the sentence is rewritten

**[Gate inputs and frames](writing-checks.md#gate-inputs-and-frames)** (5 rules, newest 2026-12-29)

- Pad checks: Check pad positions against KiCad's own pcbnew (`check_pads_kicad.py`), because rotation conventions have bitten every board
- A generated symbol can be incomplete, and every existing check passes
- A position a gate prints is in its own frame, so convert it before looking at the board
- A gate's schematic parity is against the sheets beside the board at that minute
- A gate must read the board's own netlist
<!-- index:end -->
