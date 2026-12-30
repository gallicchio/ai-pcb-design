# Writing checks that can fail

## Checks that can fail

- **When a check leaves out "the part's own nets", ask those separately.** BenchPower's check for copper under the USB-C sockets' steel shells exempted the sockets' own nets, and said "ok" through seven reviews
  over 2.1 mm2 of each port's power, up to 20 V, under mask alone. The one kind of copper that always runs there is the socket's own. (BenchPower, 2026-12-26; BenchRF asked)
- **A planted fault counts as found only if the unplanted run is clean.** A new check gave eight false alarms, and one of them had the very words that the planted run looked for. The fault itself had been
  planted upside down, outside the board's copper: "20 planted, 20 found" was wrong until the false alarms were gone. Run both, the clean one first. (BenchPower, `tools/plotted.py`, 2026-12-26; again on a private radio project, 2026-12-30)
- **Exempt by size or by role, never by reference letter** (ECP5-white-rabbit, 2026-12-24). The check that every pad
  carrying amperes hangs on its pour skipped references that start with R or C, to leave out feedback dividers. The
  5 V converter's 3.2 A shunt is an R: its pad stood outside the pour (the pour's own part list had left resistors out
  for the same reason) and was joined by 4 mm of 0.3 mm router track, through three clean runs. The check now counts a
  resistor's pad over 0.9 mm as in the current's way. Two tables that exempt the same thing for the same reason pass
  the same fault together.

- **Read the list of exceptions as a list of suspects, and fail on an entry that nothing needs.** Three faults of one board stood in a check's exemptions, each with a reason that had once been true: thermistors "at
  the power amplifier" that stood at the converter 40 mm away, a pull-up on the wrong supply, arrays drawn as single parts. And 9 of 27 entries of its distance check excused nothing; one of those numbers had since gone
  to another part. For a part whose place is its purpose, check the distance to what it serves. (CostasLink-FMC `tools/pin_distance.py`, 2026-12-29)
- **Prove every release gate can fail, and tie the proof to the checker's own md5** (DroneChirp-TXR RC2.1, 2026-12-01).
  - For each gate, copy the repository to scratch and run the gate twice: unbroken, where it must pass, and with one
    fault of its kind planted, where it must fail with a line that names that fault. Examples: a track segment deleted,
    a jack's silk line removed, a supply pin moved onto a higher rail, a document's number edited, a pad flashed into an
    SMA's antipad in the plotted Gerber.
  - Record the proof with the checker's md5, and have the release refuse a gate whose proof is missing or older than
    its checker. Shared checkers change under a release: tools/launch_check.py changed three times in one hour that
    evening, and each change was re-proved before the release ran (DroneChirp's mfg/gate_proofs.py).
- **Plant a wrong value as well as a wrong wire: a check that compares two descriptions of the circuit cannot see what only a data sheet knows.**
  A reviewer planted six faults blind in the model of a generated board: a diode turned, a shunt halved, a monitor's inputs exchanged, two
  enables exchanged, a dual diode's pins exchanged, and 1 uF for 0.1 uF on an isolator's regulator pin. The first five stopped the build,
  because the drawing is written apart from the model and KiCad's netlist of it must equal the model. The capacitor passed every stage: the
  ADuM3165 asks for 0.1 uF there and says that more "can disrupt" its regulator, and the netlist rule for that pin allowed up to 1 uF. Where a
  sheet requires a value or forbids a range, the rule states the sheet's own window and gets a planted fault just outside it.
  (BenchPower `firmware/emu/rules.py` and `test/test_rules.py`, second review, 2026-12-24)
- **A check must not take its frame from where the generator took its own.** Strips under a cage's walls were laid from the middle of one row of the connector's contacts; the check used the same row, and called
  them clear. The connector's two rows stand 0.4 mm apart, so both were 0.2 mm off, and a via and three pours were still in the true strips. Measure from something the generator did not use (here the cage's own
  holes) and print the two side by side once. (ECP5-white-rabbit, 2026-12-26)
- **A planted via can lose its net before the check sees it: read the plant back after loading.** KiCad gives a via or a track the net of
  the pad or pour that it touches when it opens a board. A proof that put a foreign via under a jack's body got the net of the
  leg's pad the first time and of a test track the second, and the check rightly found nothing. Plant a track on the bare spot, or add
  the item after loading. An exemption needs the same care: "this net near this jack is fine" also excused the one via that lay under
  it, so say how it may be there ("beside, never under"). (DroneChirp-TXR, 2026-12-24)
- **Plant faults in the circuit model itself and count what its own check sees: what the model takes on trust, it cannot find wrong.** Where one
  generator writes the model, the drawing and the board, no second description exists to compare with, and the model's check is the only gate on a
  wrong wire. Eleven faults were planted in memory in DroneSAR-C's circuit; of the ten it had to find, the check found two. Unseen: both supply
  suppressors reversed, both regulators' enables on ground, a 9 V divider set for 12 V, the clock's LVDS legs exchanged at the header, a switch's
  two control lines exchanged, an amplifier's enable tied to its supply. In each the model had been told the answer: a rail's voltage was declared
  and not derived from the regulator's pins and resistors, "rests low" was asked of a net's name and not of the pin, a diode's two pins had no
  sense, a header's pin was whatever net was put on it. A rule now derives each from the netlist and the data sheets' tables, and the planting is a
  script run with the other proofs. The circuit itself had no such fault: three reviewers had read it pin by pin.
  (DroneSAR-C `tools/prove_circuit.py`, `circuit.settings()`, 2026-12-24)
  - **Then let a loop choose the faults, because the author's own list flatters the check.** The next board's first clean pass (431 parts, no
    errors) missed 17 of 45 planted faults: a USB pair, a clock and an Ethernet line on the wrong pin are all electrically legal. A second
    description of the wiring, by pin number from the data sheets, found all 45, which proves nothing, since it was written knowing them.
    Exchanging every two neighbouring pins of every chip and leaving out every resistor, coil and bead (725 cases, 14 s) was the fair test:
    390 of 521 and 157 of 204 at first, 512 and all 204 after. It also found a hole in the model both boards share: a ground pin on a signal, and
    a supply pin on ground, passed in silence. (DroneSAR-D `tools/prove_digitizer.py sweep`, `digitizer/gen/wires.py`, 2026-12-24)
- **Measure the width and the gap of every controlled-impedance line on the finished board against the stack-up's own table; design rules only know a minimum.** A reviewer narrowed all 50 ohm lines of a 5.8 GHz board from
  0.32 to 0.20 mm (62 ohm) and the generator, KiCad's rule check and the release all passed. The generator now reads the tracks back from the board file, looks their width up in the field solver's
  table, and fails when a net has more than 1.6 mm off 50 ohm; short necks at the parts' pads are printed. Proved on the narrowed copy (3 faults) and on the real one (none).
  (RabbitEars `gen/board.py`, Kimi K3.1 Pro's second review, 2026-12-24)
  - **A number that a check assumes is a number that it does not check.** That check looked the width up in the table's rows for a 0.25 mm gap, written into its code. The pour stood at 0.20 mm,
    the check passed, and JLCPCB's engineers found it after the order was paid. It now reads the pour's own clearance, and the release measures the gap on the copper
    (`tools/impedance/check_impedance_table.py`). When a check is written, list what it takes for granted, and read each from the board. (RabbitEars, 2026-12-25)
- **A check that skips itself when its tool is missing has never run on that machine**
  (GPiBridge, 2026-11-15). `sigrok_check.py` said "skipped (no sigrok-cli)" and passed on the
  bench PC; installed, sigrok 0.6 named the VCD's channels `gpib.DIO1` where 0.5 said `DIO1`,
  and 0 of 12 recordings decoded. Install every tool a check wants on the bench PC before bench
  day, make "skipped" a loud line in the build's summary, and write files that do not depend on
  one version's naming (no `$scope` in a VCD meant for sigrok).
- **A check that passes because of what ran before it proves nothing** (GPiBridge `bare`): "a setting
  survives a reboot" passed only because the capture before it had started core 1. Put each check
  where it depends on nothing earlier in the step, or run it first.
- **When a check skips a fault class because a later step mends it, prove that on the finished board** (same board,
  2026-12-16). (DroneChirp-TXR RC3)
  - The planned-board DRC check skipped co-located holes because the router's tidy merged duplicate vias.
  - Then a fix stopped tidy from touching planned copper, which stopped the merging too. 26 stacked via pairs, two
    drill hits each, reached the finished board unreported.
  - For every skipped class, keep a check on the finished board that the class is really gone, and revisit the skip
    whenever the mending step changes.
  - When one skip turns out false, audit every other skip in the same check that rests on the same premise. The
    same check also skipped same-net vias 0.001-0.10 mm apart on the same "tidy merges them" premise. Three
    near-co-located pairs then got through a later plan.
- **A check that passes over an item must name it and fail, or carry one written reason for it.** "What I could not check" is the list where the fault is. Two checks compared
  every footprint with JLCPCB's drawing of its part. One left out a part without a code and said nothing; the other printed "? cannot fetch footprint" and exited 0. The one part they
  both missed had its pads turned by 90 degrees. (ECP5-white-rabbit, 2026-12-26)
  - Start from everything on the board and take away what was compared; never start from what can be compared. What is left over must be empty: 827 placed = 820 + 2 + 4 + 1, each group with its witness.
  - In a review of a check, read every `continue`, `except` and "?" first, and ask what comes out of the program when it is taken.
  - An excuse is for one name, gives its reason, and fails when it matches nothing any more. (`tools/lands/check_lands.py` does all three.)
- **Every check rev A had asked whether things were connected and correctly sized; none asked what they did together.** (CostasLink rev A, 2026-10-29)
  - **What passed it:** DRC, ERC, the net and detour checks, the field-solved launches, the gerber parser and five reviews.
  - **The rule:** a check that simulates the circuit as laid out is the only one that sees a stub, a ground return or a shared rail.
- **A tool that walks copper takes its layers from the stack's own file, and a net it cannot walk is an error.**
  The latency tool named the six-layer board's inner layers. On eight, a track on In5 joined no via in its walk, the
  net came out as 0 mm and was left out of "the longest": 13 of 16 transmit legs. For two days the eight-layer
  board's turnaround was reported as 1.26 to 1.37 ns; it is 1.44. I told Jason eight layers had bought 0.18 ns; it
  was 0.09. (CostasLink-FMC, 2026-11-27)
  - After a change of stack, grep every tool for layer names.
  - A length of 0 on a net that has copper is a failure of the tool. Count such nets and exit non-zero.
  - Two gates printed the same line's length side by side, 81 mm and 92 mm, in one report. **When two tools measure
    one thing, compare them once.**
- **A new gate's limit set so that today's board passes is a gate that has measured nothing.** The gate for nets
  with no chip pin found a loop filter's capacitor 7 mm from its resistor; I set its limit at 8 mm with a reason, and
  an hour later that capacitor's node was the one net no rip-up could join. When a new check's first finding is
  inconvenient, fix the finding. (CostasLink-FMC, 2026-11-27)
- **A release script that prints each gate's last lines hides every line before them.** The rail-resistance tool
  printed "UNREACHED" for 27 supply pins, four whole rails among them, and only the last rail's line fell in the
  eight lines the release run showed. A gate reports its own verdict on its last line and exits non-zero; the
  release run shows that, not a tail. (CostasLink-FMC, 2026-11-27)
- **A tool that walks copper needs every way two things can be joined, and a count of what it could not reach.**
  Found missing, one after another, in two tools that had "worked" for weeks: a via standing in a pad with no track
  between them; a pin drawn as two pads (a regulator's output and its tab: the source was on one and the copper on
  the other); a track running through a pad without ending in it; two track ends a few hundredths apart inside each
  other's round caps; and **KiCad's custom-shaped pads, whose `(size)` is the anchor's and not the copper's** (a
  QFN's chamfered corner pins: 0.19 mm in the file for a 0.25 x 0.83 mm pad; take the primitives' polygon). (CostasLink-FMC, 2026-11-27)
  A **router** has the same fault: one that keeps clear of a custom pad's `(size)` runs a track over its corner (BenchRF, 2026-12-23).
- **When a tool fails to reach something DRC says is joined, make it say where the island ends** (its nodes' box and
  the nearest reached copper). Each of the five gaps above took one run to see that way and none by reading code. (CostasLink-FMC, 2026-11-27)
- **Every gate's exit status is part of the gate.** The DRC wrapper printed its counts and returned 0 whatever it
  found; the release's gates passed a board with a DRC error on it. A wrapper that summarises a tool must fail
  when the tool found a failure, and the summary of the gates must be read from exit statuses, not from the eye.
  See also "A release script that prints each gate's last lines hides every line before them", which asks the same
  of each gate's last line. (CostasLink-FMC, 2026-11-27)
- **Turn each of the last board's bench findings into a gate on the routed copper, not a line in the notes**
  (CostasLink-FMC rev B, 2026-12-02). Rev A's list of changes said a reference clock 0.14 mm from a drive-ladder net
  put sidebands on the carrier. Rev B's notes counted that row as applied. The routed board still ran its reference
  2.6 mm alongside a transmit baseband net, 0.25 mm away on an inner layer, because nothing measured it. Rev A's
  "the 5 V current through one 0.25 mm via" was likewise covered only by a resistance gate, and the board fed its
  12 V (852 mA) through 2.6 mm of 0.15 mm track. What caught both, once written:
  - a check of named net classes' spacing on the routed board (`tools/ref_clear.py`). A layer cost that keeps the
    references off the baseband's inner layers did not meet it: the next route ran them 0.34 mm from the
    baseband's short pieces on the outer layers instead. What met it was a halo: while the router searches for a
    reference net, the baseband's tracks and vias stand 0.5 mm wider, for that net alone (`gen/routing.py _halo`);
  - each part's current from the circuit model carried along its own copper and judged per track and via
    (`tools/rail_drop.py`, IPC-2221), with a post-route step that widens what is over where room allows.

  Go through the previous revision's list row by row, and for each row name the file and line where it is met
  (CostasLink-FMC `docs/REVA_ROWS.md`). A plan that says "each row is applied" and cites 13 of 92 has not been
  checked.
- **A check that compares numbers must fail on NaN, and on a part outside its model.** CostasLink-FMC's
  `sim/thermal.py` kept the board's old 120 mm length after the board grew to 168 mm. Nine of its sixteen parts
  (the PA, the driver, both LNAs, the modulator, three regulators, both bucks) fell off the grid: their slices
  were empty, their temperatures NaN, and `NaN > limit` is false, so the gate passed them for days. Corrected, the
  PA's lead was 93 C at 2 m/s against its 85 C rating. Take every size from the board file, never a constant;
  reject non-finite results and any part outside the model; list what was modeled and what was not. (CostasLink-FMC design review round 1, 2026-12-16)
- **A count the notes promise must be counted again on the routed board, by the release gate.** The notes said
  the PA's paddle got nine vias on 12-08. A later route ran a 0.5 mm supply track on In4 through the paddle, and
  the via tool, which only adds vias where every layer is clear, kept two. Nothing failed. Check the routed board
  for each thermal and RF via count the design relies on, and reserve a hot part's via field before routing (as
  the layer markers' spot, above). (CostasLink-FMC design review round 1, 2026-12-16)
- **A current path the model does not carry is a path no gate checks.** The DC jack's reverse-polarity diode (an
  SS34, up to 2.5 A for the card and two mast feeds) sat on bare pads with 0.2 mm tracks, though the generator's
  heavy-net table asked 1.2 and 1.0 mm. The router had not used those widths, and the current gate saw nothing,
  because the model feeds the bus from the FMC's eFuse alone and gives the jack's path a fraction of a mA. Found by
  an agent checking a reviewer's note on two 0.4 mm necks. For every second source (a jack, a battery, a bias
  tee), give the model its worst-case current, and make the gate compare each heavy net's laid width against its
  table entry, not only the model's current. (CostasLink-FMC design review round 1, 2026-12-16)
- **A check that measures nothing must fail, not pass.** launch_check's gerber mode passed for days while measuring
  nothing: it globbed *.gbr where KiCad wrote Protel extensions, and a missing board height put its samples 55 mm off
  the board. Every check should print what it measured (files read, points sampled) and fail on zero. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  A before/after comparison too: on DroneChirp RC3 a repair step's skew check read zero pairs in a test tree, took that as "no change", and did the wrong repair.
- **Net names come in two forms,** plain (`CLK_Q2P`) and hierarchical (`/clock/CLK_Q2P`). Twice in one night, a
  comparison between the two silently matched nothing: a crosstalk check returned an empty result, and an EM model
  left its main line unconnected. Normalise net names in one helper, and make every lookup fail loudly on zero
  matches. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Mutation-test the checkers.** Plant faults: swap a P/N pair through a termination, put a SAW or multi-pin part in a
  path, route a path through a DNP part. A walker that misses them passes boards that are wrong. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - **Plant wrong pull-ups, straps and setting resistors too.** A pin audit that reads supply pins and signal pairs passed 10 of 12: an
    output-enable pull-up moved to ground, a detector's TADJ on its supply, two converters at one address. A table of "this pin,
    through a resistor, to this net" caught all ten in a second. (BenchRF design review, `tools/straps_check.py`, 2026-12-23)
  - **Read the planted copy back, and run an untouched copy as the control.** Twice the planting was wrong and the result looked
    right: a moved settings file made every case "caught", and a careless edit dropped pins instead of moving them. (the same review)
  - **Plant exchanged bus lines, turned diodes and MOSFETs, and wrong feedback resistors.** Supply-pin and pair checks passed eight such faults of twelve: two DAC
    bits, a memory line, TDI with TDO, a 5 V regulator set to 6.8 V, the catch diode, the input MOSFET. One table of "this pin, on this net" from the data sheets'
    pin tables, and one line of arithmetic a regulator, caught all but a chip on the wrong rail inside its own range. (a private radar receiver board, 2026-12-23, `tools/check_values.py`)
- **"Every jack can reach every jack" does not check a switch matrix: compare every throw with the firmware's table.** Two trunk lines swapped at one
  switch left all 32 routes possible, each through the other's throw, and the path walk passed it. Walking the board file and holding each of
  the 208 throws and 104 control lines against the table the firmware is built with caught it. Plant such a swap in a copy of the board before
  believing the check. (BenchRF, `tools/path_walk.py`, 2026-12-23)
- **A step that only prints its numbers is not a check.** The build printed four placements' clock rates, three of them under the
  clock needed, and ended with "every check passed". Give each step a condition and an exit code; print the numbers as
  well. (a private radar receiver board, 2026-12-23)
- **An input that floats only in some states passes every netlist check.** 24 expander inputs hung on USB-C CC lines that have a pull-up only while the port offers
  something. An emulated board that asks at every moment who drives each input found them; 100 k to ground on each (BenchPower, 2026-12-23).
- **Processes that share a cache file must write it whole or not at all:** to a name of their own, then `os.replace`. Twice in one day a reader met half a file
  and a test failed that had nothing wrong with it (BenchPower, 2026-12-23).
- **Before two variants of one test run side by side, give each its own build files, and check that the two builds differ.** DroneSAR's driver test runs twice, the second time with the
  models reading their data sheets the other way. Both compiled to one `cosim.vvp`; run after each other that was right, and from the evening the test script began to run them
  together either could have simulated the other's build and still said "all ok". Found by reading, before it had been run so. Now each has its own name, and the two files and the two printouts were compared.
  (DroneSAR, 2026-12-26)
- **A check that needs the board in another form exports it itself, every time.** RabbitEars' test of live copper against its metal shell read a JSON of the copper that a field solve had made from a frozen copy of
  the board, with 26 more vias and another gate than the board that was ordered. It said "0 faults" of the wrong board. Nothing was wrong on the right one, but nobody had looked. Now one small function exports the present
  board and returns it (2 s), and a check that is pointed at another copy prints which. (RabbitEars `tools/copper_now.py`, 2026-12-26)
- **A release is stale when its scripts have changed, not only when its board has.** The folder kept the board file's sha256 and nothing else, so the check said that the release was of this
  board for a day and a half, while its notes and its Gerber zip lacked the request for tabbed assembly rails that the script had been given seven hours after they were made. Keep two sums: the board's, and one over every
  script and table that turns it into the order's files. A changed comment then asks for a needless new release, which costs a minute. (DroneSAR's `tools/release_age.py`, proved with a changed script and a changed board, 2026-12-26)
- **A step that installs a checked copy refuses when the sources have changed since the copy was made.** CostasLink-FMC's gates run on a copy of the project, and `--install` brings the copy's
  board back. Called right after an edit, it installed the copy from before the edit, over the new board, and reported "1 gate not met, known": the old board's result. It was noticed only by the
  log's time. Now the copy carries one hash over the sources, and the install compares it. (`tools/trial_checks.py`, 2026-12-26)
- **`hasattr(x, "Name") else False` round a tool's API turns a check off without a word when the name changes.** KiCad 10's Python has `PCB_SHAPE.IsSolidFill`, not `IsFilled`; a guard of this
  kind made a label placer blind to 216 filled marks, and nobody can say since when. Let the missing name raise. (CostasLink-FMC, KiCad 10, 2026-12-26)
- **A table of names inside a check is itself checked: a key that matches nothing fails.** A release script held the highest
  voltage of each supply as a dictionary keyed by net name, with 5.25 V for anything not listed, and its 9 V rail was written
  "V9" where the net is "9V0". From the day it was written the 9 V rail's capacitors were tested against 5.25 V, and a 10 uF
  16 V part on 9 V, under the script's own rule of 1.9 times, passed. It was found only when a new rail was added beside it. Every key of such
  a table must be the name of something that exists, and every rail must have a row: the default belongs to no rail.
  (DroneSAR-C, `head/mfg/make_release.py`, 2026-12-24)
- **A solder-mask check measures two distances, and the second one against every piece of copper, pours included.** On a released board
  the narrowest strip of mask between two openings was 0.12 mm, which is good, and a check of that alone would have passed. The distance from each opening to the nearest
  copper of another net was 0.025 mm at 296 ball openings of a 0.8 mm pitch grid, to the ground pour, where the fabricator asks 0.09 mm: the footprint opened the mask 0.075 mm round
  each land and the pour had filled in between the balls. KiCad's DRC says nothing about it while the project's `solder_mask_to_copper_clearance` is 0, which is its default. Set it to the
  fabricator's 0.09 mm: on ECP5-white-rabbit, with the same footprint, DRC then named 47 of 175 places, so it is a first line and not the measurement. **KiCad 10 behaved as if it measured from the pad and not from its opening:** on a board whose openings are 0.03 mm larger than the pads, a via 0.081 mm
  from an opening in the plots was not named at 0.09 or 0.10, only at 0.115 (RabbitEars, 2026-12-29). Measure on the plotted layers, since that is where the pour is, and let the release refuse on it.
  An opening equal to the land leaves 0.10 mm and changes no copper. The margin alone does not tell: a 256-ball part with the same margin, 0.32 mm lands and no pour
  on that face measured 0.115 mm, and the fabricator's X-ray pictures of its first revision show no bridge (ECP5-2ADC-2DAC); the same
  footprint with tracks laid closer to its lands measured 0.062 mm, 137 places under the limit, in a release that had passed DRC (DroneSAR-D, 2026-12-26).
  A via in the pad of a fine-pitch part is a second way there: its 0.4 mm pad reached past the pin's own land, 0.081 mm from the next pin's opening, found only after the order (RabbitEars, 2026-12-26). The rule itself is in
  [manufacturing/fab-package-and-order.md](../manufacturing/fab-package-and-order.md#jlcpcb-capabilities-and-limits).
  (DroneChirp-ECP5, `tools/mask_dams.py`, proved with four planted faults, 2026-12-26; found before any order)

- **Start a simulated board as a person does: cold, and at once. Make its readings as late and as few as the chip's.** A walking magnet's test let the
  board rest for 60 s before each walk, and so never showed that a child would wait 70 s for the coils' pulse limit after plugging in, and 92 s
  between walks. The same board handed the firmware one perfect current reading per tick. With readings a tick old, or a few samples long, the
  firmware called good coils shorted and never used them again. The compiled program on an emulated chip showed both; the host's tests now check the wait itself, and mix each
  reading with the one before. (HappyBFieldDay, 2026-12-24; simulated and emulated, not measured)

- **Judge each land of a pad number by itself.** A socket's four shell legs, an edge jack's legs on two faces and an exposed pad cut into windows are one number each. A mask test that took the
  sum of the lands' openings passed a leg that was covered, because its brothers were open. Take the worst land, ask both faces, and plant one covered leg of several. (BenchRF, 2026-12-26; true of BenchPower's
  copy too)
- **Ask of every gate what it skipped, before what it found.** One evening on one pair of boards: a check that "nothing but ground lies near a screw hole" had asked tracks, vias and outer pours, and the 3.3 V plane inside stood 0.21 mm
  from the wall of all four; "0.20 mm from every via" was measured on the inner layers, and outside 13 stood at 0.175; a heat model failed its own limit and nobody knew, because no build ran it. Write into the check's last line how
  many things of each kind it asked, and let the build run every script that can fail. (DroneSAR, 2026-12-26)
- **The distance to an empty shape is NaN, and NaN compares false both ways.** `distance(hole, copper - pads) >= 0.2` failed a good board as soon as a tile of the pour lay wholly inside a pad; written the other way round it would have passed
  a bad one. Say what an empty rest means before asking its distance. (DroneSAR-D, `tools/plotted.py`, 2026-12-26)
- **Judge the file that is sent with a reader that shares nothing with its writer.** The head's placement file was checked by the functions that had written it. The second board's judge, which lays the assembler's drawings on the plotted pads,
  found nothing wrong in it and saw all 948 planted turns and shifts, cathodes included: a sister board's tool is a second opinion that already exists. (DroneSAR, 2026-12-26)
- **Walk the gates again when the design is thought finished, and on the plotted files.** Eight reviews had come and been answered, and the last ones said to order BenchRF. The walk through `gates.md` found
  no fiducial (one review had named it and was answered with the fab's rails), loose pour under the title block, 5 V bare under the USB shell, 3.3 V 0.2 mm from the wall of all seven screw holes, and shell legs that nobody was asked to solder; a sister
  board's session found the lights' moisture level. None was a fault of the circuit, and none is what a reader of schematics looks for. (BenchRF, 2026-12-26)
- **A check that finds its parts by a list of names must stop at a name it does not know.** The ink under upright SMA jacks went by two footprint names; the next revision gave two jacks a
  slimmer footprint, and they were passed over with "ok" while four lines ran bare under their bases. Match by the start of the name or by the part, and fail on any part of that kind that is
  neither on the list nor on a list of exceptions with a reason. (CostasLink-FMC rev C `tools/shell_ink.py`, 2026-12-26, found in review)
- **A rule that one board's check learned belongs in the model that its sister boards share, and it stops at a part it does not know.** The RF head's check held each linear regulator's output
  capacitance to its sheet. The digitizer of the same set, made later from the same model, had not inherited the rule, and one regulator had 10.8 uF where 10 are allowed. The table of limits now stands in the shared
  model, for every regulator of both boards; one without an entry is an error, "no range given" with its reason is an entry. **Take a hand-kept figure from the model too:** the table of loads for the neck
  check lacked a quarter of the power amplifier's current; it now fails when it asks for less than the circuit's own sum. (DroneSAR, 2026-12-26)
- **One command runs every gate, and fails on a check that nobody runs.** Two boards had 37 checks in as many commands; one had been failing unseen, and one had never been asked of the board it was written for.
  The runner holds a table: board, gate number, question, command. It lists the check scripts in the folder, and a script that is neither in the table nor excused by name is a fault. Side by side they
  take 30 s, so they are run after every change. DroneSAR `tools/gates.py`. (DroneSAR, 2026-12-26)

- **A reader and its test made by one hand share that hand's misunderstanding: take the pattern from the source once, and count losses against what was asked for.** A recording's reader took "transmitting" to be set in every packet of a
  sweep; the simulated recordings, written by the same author, had it so, and the hardware clears it in the last one: every real sweep would have been thrown away. The pattern now comes from the gateware's own simulation and both use it. The
  same evening a program judged a satellite receiver's record by the spacing it saw, so a record with every second message lost was "0 missing"; it now asks for the rate that was set. (DroneSAR, 2026-12-29)
- **Profile a slow gate before splitting it, and hold the fast one to the old one's text.** One board's check of the plotted copper took 6 minutes,
  and its planted-fault twin 8. 90 % of it was one line: every hole asked shapely's `STRtree` for the copper it touches, and each answer walked a
  plane's outline of thousands of corners again. Asked the other way, `STRtree(holes).query(copper)`, each plane is prepared once for
  all its holes: 35 s each, the same output to the letter, planted faults included. Splitting it over two processes, tried first, had
  only halved it. Gates that only read the finished board can also run side by side, if the runner hashes the board before and after.
  (CostasLink-FMC, 2026-12-28; shapely 2)

## Gate inputs and frames

- **Pad checks.** Check pad positions against KiCad's own pcbnew
  (`check_pads_kicad.py`), because rotation conventions have bitten every board.
- **A generated symbol can be incomplete, and every existing check passes** (CostasLink, 2026-10-09,
  Response 8: the pin audit found nine of the PE43711's grounds, the HMC536's paddle and the SMA's
  centre pin without a net; ERC, the netlist walk and the sign-off renders all said fine).  The gate
  that catches it: for every component, every pad of its library footprint must carry a net or a
  no-connect flag (tools/net_check.py).  A vendored connector footprint numbered unlike its symbol
  (JLCPCB's SMA: legs 1-4, centre 5; KiCad's Conn_Coaxial: 1 centre, 2 shield) is the same fault:
  renumber the footprint's pads to the symbol's pins in the generator.
- **A position a gate prints is in its own frame, so convert it before looking at the board.** (DroneChirp-TXR,
  2026-12-10.)
  - The pod's launch_check prints the design frame, with the outline's corner at (25, 25). The file is in page mm,
    with the corner at (30, 15). checks.py prints board mm, with the corner at (0, 0).
  - A failure "at (69.86, 60.46)" was taken as board mm. That pointed at a +3V3_RF via diamond, and two fixes
    followed: a rule that grown vias must not touch, and a guard on grown vias.
  - The real spot was board (44.86, 35.46), where grow_vias had added a +5V second via 0.31 mm from G1_N1's In2
    line. Its antipad cut the line's In3 reference.
  - **Convert with tools/board_frame.py, then list what is near the point on the file itself, before blaming
    anything.** A tool's guard must test where each via lands (a new via's spot, a nudge's spot), not only the via
    the item names.
- **A gate's schematic parity is against the sheets beside the board at that minute.** While another agent regenerates
  the schematic, the same board went from 0 to 217 parity items in three minutes. Gate a frozen board against the
  committed sheets (tools/podfix/parity.sh BOARD TAG SHEETDIR). (DroneChirp-TXR)
- **A gate must read the board's own netlist** (same board). (DroneChirp-TXR RC3, 2026-12-15)
  - The thermal and heater gates read the main tree's netlist for every revision-10 run. It was two revisions old:
    824 parts against 994, with other heater transistors and shunts.
  - Pass the board's netlist explicitly and record its md5 in the gate output.
  - The committed netlist file must be the sheets' own. Part numbers were edited into the sheets and the board 90
    minutes after the last export; for five days the pin audit passed on the old part and had no table at all for the
    ordered one, and KiCad's parity said nothing, because it reads the sheets. `tools/netlist_fresh.py` exports again
    into a scratch folder and compares part by part (4 s); it is a release gate, proved with a changed part number.
    (DroneChirp-TXR, found in a redraw, 2026-12-29)

## Pin audit against the distributor

- **Compare every symbol's pins with the distributor's drawing.**  AMOD-and-RFMOD's `scripts/check_pinouts.py` reads the
  pin names of each LCSC code from EasyEDA and sets them beside the schematic symbol's: on AMOD-C it found a dual
  transistor whose pins were another part's order and a SAW filter whose output was on a ground pad.  The rest of its
  differences are naming ("+" against IN+); read each against the maker's table and say so in the board's DOA list. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **Keep the polarised two-pin parts in the pin-name check.** (motor-pid rev A, 2026-10-29)
  - AMOD's `check_pinouts.py` skips Device:D, LED and C. On motor-pid the diodes, LEDs and electrolytics are exactly where a numbering difference hurts.
  - JLCPCB's KT-0805G numbers its anode 1, so a pin-number fit says +180; at 0, their cathode pad lies on ours, as GPiBridge's preview showed.
- **EasyEDA's `c_spicepin` is the SPICE order, not always the printed pin number.** (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - Pairing names by it made the PAM8302's pin 2 read IN- and its pin 8 NC.
  - The printed number is the pin group's numeric text; use that when the two differ.
- **A second witness for a part's pins need not be a second transcription.** KiCad's library and an earlier board's
  library are symbols drawn by someone else from the same data sheet, and a built board's symbols have been proven
  by the board. Compare by program, pin number against name, and only read a sheet twice where no such symbol
  exists. Three traps in that comparison: a library names a symbol by part and package, and the same part in
  another package has the same pin count and a different numbering, so match the package; a symbol with unnamed
  pins (an op-amp, a gate) witnesses nothing; and a fuzzy match on names will pair AVDD with DRVDD, so match
  supplies exactly. (CostasLink-FMC, 2026-11-25)
- **JLCPCB's symbol server refuses automated requests** (HTTP 403 on 2026-11-25). Do not plan on it as a witness. (CostasLink-FMC, 2026-11-25)
- **What the second witness found.** A second, independent reading of 23 pin tables agreed with the first on every
  pin. What the comparison did catch was the wrong variant, and my own comparison code pairing the wrong supplies.
  Expect a second witness to catch what was read, not how. (CostasLink-FMC, 2026-11-25)
- **Check every copper pad on the PCB for a net,** not only the netlist. Footprints missing from an exposed-pad table
  left two bucks' and an ADC's thermal pads unconnected. pcb_check now lists no-net pads. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## Electrical rules on a circuit model

- **A pin held only by resistors is a level nobody drives, so somebody must compute it.** An enable limited to
  5.5 V on a divider from a 12 V bus, a pull-up to a rail above the pin's maximum: make the model (the typed
  circuit model of "Make the circuit a typed model before anything is drawn",
  `guide/build-system/generators-and-build.md`) solve every
  such net with its supplies at their highest and compare with each pin's limit. (CostasLink-FMC, 2026-11-25)
- **A rule that fails correct circuits will be switched off, so make it right.** The first level rule compared a
  driver's output at its rated load current (12 or 24 mA) with a CMOS input that draws none, and took one rail at
  its lowest for the driver and its highest for the receiver. It failed every translator on the board. Use the
  data sheet's 100 uA row when the load is inputs and resistors of 1 kohm or more, and one voltage for a rail both
  pins share. Then re-run the deliberately wired faults ("Test the rules with faults wired in on purpose") to see
  that the rule still bites. (CostasLink-FMC, 2026-11-25)
- **Run every electrical rule on every pin in every power state, and name the states.** Here: each I/O voltage a
  carrier can give; that voltage off (a blank EEPROM); the auxiliary supply alone; the jack alone; the jack and the
  carrier together; the wrong supply in the jack. A fault that exists in one state only (3.3 V into a pin whose
  supply is off) is found by none of the others. (CostasLink-FMC, 2026-11-25)
- **Test the rules with faults wired in on purpose.** A file of small circuits, each with one fault and the rule
  that must catch it (a 3.3 V output on a 1.8 V pin, a crossed pair, a trigger line with no pull-down, an LDO with no
  headroom, an enable pulled up to 12 V). Re-run it whenever a rule changes: a rule relaxed to stop false alarms must
  still catch its fault. (CostasLink-FMC, 2026-11-25)
- **A split-supply part's ranges are across two pins.** A TLV3801 or OPA2388 on +2.5 and -2.5 V has 2.5 V on its
  positive pin, under its 2.7 V minimum, and 5 V across it, inside. The model's supply rule takes a definition's
  "relative_to" pin; without it every such part is a false error or, worse, a waived one. (CostasLink-FMC, 2026-11-25)
- **A parts list checked against itself passes whatever it says.** Compare the assembly file with the parts on the panel's own board file, both ways, and count the parts marked
  "not fitted" there. (RabbitEars, 2026-12-24, found by an outside review.)
- **Outputs that share a line with their own selects are not two drivers.** The rule allows several outputs on a
  net when each is declared released by a different select (a DAC chain's and an ADC's data-out on one MISO). (CostasLink-FMC, 2026-11-25)
- **A supply-state check must model what the other board drives, and the milliseconds in which this board's own supply is
  still rising.** The checker had states for "running", "host unpowered" and "regulator off", and passed. The host's lines
  were typed as passive contacts, so it could not see that a hot-plugged module with a soft-start switch has its host's
  3.3 V on its logic pins for 13 ms before its own supply arrives. Typing the contacts as outputs of the host's rail and
  adding the state "plugged in, load switch still rising" found the pin at fault (an ADC input rated to its supply + 0.3 V;
  10 k in series limits the current and does not bring the voltage within the rating, as an outside review pointed out: the connection was removed), and showed that the bus pins of three other parts are rated to 5.5 V or more whatever their supply.
  Test such a check by giving it a known fault. (RabbitEars, 2026-12-23.)
  **Nor may the other board's outputs take their supply from the rail this board is handed at the same connector**:
  switching this board off in the model then switches its neighbour's drivers off with it. A radar head's check
  passed "head unpowered" that way. Given the controller as a board on its own supply and a state "head off,
  controller driving", it listed the four synthesizer inputs an outside review had named (rated to 0.3 V over the
  supply; 9.6 mA through each 330 ohm) and a fifth the review had not: the amplifier's enable, whose data sheet says
  "turn off PA enable prior to turning off VCC". Mend the check before answering the finding: it knows the netlist
  better than the reviewer. A state that no part on the board can prevent is listed at every build as notes, beside
  the interface rule that forbids it and the logic that keeps the rule. (DroneSAR, Kimi K3.1 Pro's review, 2026-12-24)
- **Give the model a state for each moment of power-up: "3.3 V is up and the supplies it switches on are not yet",** and let an input with no stated limit take 1 mA
  there, not 10. Two oscillators' I2C pull-ups went to the system's 3.3 V, which rises before the oscillators' own regulators; their sheet wants the pull-ups on
  the part's own supply. The model had seven states, none of them this one, and its default of 10 mA hid the 1.5 mA in another. With the state and the lower
  default the rule finds the fault when it is planted. (ECP5-white-rabbit, found by an outside review, 2026-12-24)
- **Before a design gets its first 0 ohm link or not-fitted option, run the whole build on one.** Two links that choose a
  regulator's voltage (one fitted, one not) stopped the build four times, each at a check that had never met one: the passive
  picker had no code for 0R; the circuit model called the net that only the not-fitted part completes a one-pin net; the
  silkscreen check found the board's title over the new pad; the release's value check divided the ordered value by the
  asked one. The model now holds a net completed only by a not-fitted part to be an option, and the release compares by
  difference. (DroneSAR-C, 2026-12-24; `gen/model.py` is BenchRF's, so its next user meets the same)
- **A check that remembers what it has seen must remember all that it compares.** One skipped the codes it had read, so a wrong part with a code that is right elsewhere on the board passed.
  Only a planted fault showed it. (DroneSAR-D, 2026-12-25)
- **A planted copy differs from the original in its fault alone, its file name too, and the test asks for that fault's own message.** Copies with other names stopped the release because
  the plots are named after the board, not because of the fault. (DroneSAR-D, 2026-12-25)
- **When a gate's limit is lowered for one region, another gate must ask there what the first no longer asks.** Between a 0.8 mm ball grid's vias no gap can be 0.5 mm wide, so the neck check asks 0.15 there,
  and the supply solution asks 2 A/mm of all the gaps together. Then run the changed gates on the old, faulty board: they must still fail it. (DroneSAR-D, 2026-12-25)

## Rail resistance tool

- **A copper graph's T-junction test: the copper's overlap, not the end point inside the other track** (same day).
  A rail-resistance tool joined a track's end to another track's body only when the end point lay within the other's
  half width. A 0.2 mm track ending exactly on another's edge (0.1000 mm from its centre line) failed that by the
  float's last digit, though the two overlapped by 0.2 mm and DRC joined them; a chip pin read "unreached". Test the
  distance against both half widths less the minimum overlap the thin-join check asks (0.05 mm). (CostasLink-FMC rev B, 2026-12-09)
- **A rail resistance tool that makes one node of a net's whole pour on a layer shorts its islands together** (same
  day). CostasLink-FMC's rail_drop linked every via and pad inside any of a rail's fill polygons on a layer to one
  zero-resistance node. A supply poured on the power layer in fifteen separate pieces then read as one sheet:
  3V3_D's far end showed a 35 mm jump for 12 mOhm, and seven pins on three other rails (N2V5 up to 323 mOhm, a
  2.5 V rail 53 mV at its current) passed the gate on every board until then. Make each filled polygon (each island)
  its own node, and join the tracks that end in or cross an island. Each island is still one point, so the figure
  stays a lower bound. Test a resistance tool on a rail you know is broken in pieces before trusting its passes. (CostasLink-FMC D+2, 2026-12-16)
- **DRC's `connection_width` says a neck is thin, not whether anything needs it.** Shrink every filled polygon by half the limit and count each net's pieces again: the
  same count means every neck was spare copper. Call `Unfracture()` first: a filled polygon's holes are joined to its edge by slits, and shrinking opens them into false
  cuts. (KiCad 10.0.7, a private radar receiver board, 2026-12-23)
