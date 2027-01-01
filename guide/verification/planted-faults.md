# Planted faults

How to show that a check or a test can fail: a fault is put in on purpose, and the check has to find it. How a check is written is in
`writing-checks.md`.

## Faults planted on purpose

- **A planted fault counts as found only if the unplanted run is clean.** A new check gave eight false alarms, and one of them had the very words that the planted run looked for. The fault itself had been
  planted upside down, outside the board's copper: "20 planted, 20 found" was wrong until the false alarms were gone. Run both, the clean one first. (BenchPower, `tools/plotted.py`, 2026-12-26; again on a private radio project, 2026-12-30)
  Where the board still has findings, compare the planted run's list with the unplanted one's, or an old finding makes every plant look found. (a
  private radio project, 2026-12-30)
  The unplanted run also shows a test that has begun to fail by itself: one "found" its fault by a chance of timing that failed without the fault too,
  and a bench whose folder had not been copied "noticed" everything. A typing mistake in the test's own file ends the program with an error as well.
  So a fault counts only when at least one criterion fails with a new message that has the expected words. Planted in a copy of the input held in
  memory, 23 faults took two seconds and no file had to be put back. (a private radio project, 2026-12-30; simulated; Verilator 5.053)
  A second check of the same project still took any failed criterion for proof. A reviewer had to run all its 17 planted scenarios without their fault
  to show that each is found for its own reason. Write the expected criterion into the scenario. (a private radio project, 2026-12-31; shown in an
  independent review)
  Give each plant the words that its finding must hold. A 50 V via planted 0.19 mm from a track was "found" because it also touched the pour round it;
  the rule under test could have been missing. (a private radio project, 2026-12-31)
- **Run a new check on the old board first: it must find the known fault with the known number.** A check written after the cure has never seen the
  illness. Those written for two reviews of one board were run on the uncured copper before the cured: one gave the reader's distances, 1.64, 1.92 and
  3.36 mm, to the hundredth, another the reader's 1.62 mm² and more places than the reader had named. On the cured board they find nothing. (a private
  radio project, 2026-12-31; measured on board files)
- **Let a planted fault name every check that may rightly see it, and say why in a comment.** One was seen by "frames reach their unit" until another
  author's unfinished work changed what address 0 means; then "the other unit gets none of them" saw it, and the runner reported the fault as not seen.
  (a private radio project, 2026-12-30)
- **Prove every release gate can fail, and tie the proof to the checker's own md5** (DroneChirp-TXR RC2.1, 2026-12-01).
  - For each gate, copy the repository to scratch and run the gate twice: unbroken, where it must pass, and with one
    fault of its kind planted, where it must fail with a line that names that fault. Examples: a track segment deleted,
    a jack's silk line removed, a supply pin moved onto a higher rail, a document's number edited, a pad flashed into an
    SMA's antipad in the plotted Gerber.
  - Record the proof with the checker's md5, and have the release refuse a gate whose proof is missing or older than
    its checker. Shared checkers change under a release: tools/launch_check.py changed three times in one hour that
    evening, and each change was re-proved before the release ran (DroneChirp's mfg/gate_proofs.py).
  - **After each change of a test, plant the faults that it must see again.** A fault had been seen; then the scenario got one more step ahead of the
    check, and the same fault passed, because the state that the check asked for holds by itself for a moment after a restart. Wait longer than that
    state lasts by itself, then ask. (a private radio project, 2026-12-31; found by the whole check)
  - **When a limit is widened, put the fault in again and see how far it lies from the new limit.** A share of messages that must arrive went from 90
    to 60 %. The planted fault still failed in 12 of 12 runs, but with single flows at 58 and 65 %, while a good program loses 1.1 %: a fault that
    costs a third would pass. Keep the wide limit for one run, and add one for the mean of several. (a private radio project, 2026-12-31; simulated by
    a third reader)
- **Plant a wrong value as well as a wrong wire: a check that compares two descriptions of the circuit cannot see what only a data sheet knows.**
  A reviewer planted six faults blind in the model of a generated board: a diode turned, a shunt halved, a monitor's inputs exchanged, two
  enables exchanged, a dual diode's pins exchanged, and 1 uF for 0.1 uF on an isolator's regulator pin. The first five stopped the build,
  because the drawing is written apart from the model and KiCad's netlist of it must equal the model. The capacitor passed every stage: the
  ADuM3165 asks for 0.1 uF there and says that more "can disrupt" its regulator, and the netlist rule for that pin allowed up to 1 uF. Where a
  sheet requires a value or forbids a range, the rule states the sheet's own window and gets a planted fault just outside it.
  (BenchPower `firmware/emu/rules.py` and `test/test_rules.py`, second review, 2026-12-24)
  One check that read KiCad's netlist and nothing else, with 18 planted faults, found a capacitor rated 50 V on a 50 V rail. The electrical rules, the
  model's own rules and several looks at the drawing had passed it. (a private radio project, 2026-12-30)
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
- **Take each cure out once, and watch its test turn red.** Of seven cures after a review six did. The seventh guards a moment that no scenario
  produces; it is now written down as untested. (a private radio project, 2026-12-30; simulated)
  And it must turn red for the reason that you give. A bring-up test "without the frame line" could not fail in its first version; with a frame line
  that drifts, the difference is 900 clocks after three frames. (a private radio project, 2026-12-30; simulated)
  Plant the old rule as well as the new one: a program's band edges were said to be wrong at two frequencies, and the comparison found a third. (125 steps; a
  private radio project, 2026-12-30)
  A third reader did it 31 times to one program, in minutes each: 25 cures made their test fail. Of the other six, two were the halves of a double
  guard, two were seen by another test or another build than the one named, and two by none. (a private radio project, 2026-12-31; simulated)
- **After a round of cures plant all the faults again, not only the new ones.** Seven of a hundred were no longer seen: a second guard stood in front
  of the first by then, or the words of a message had changed. **When the other side cures its fault, look at your own guard against it.** A cap
  behind another program's rounding was no longer reached, so a fault planted in the cap passed. The test now makes the other side wrong on purpose.
  (a private radio project, 2026-12-31; simulated)
- **A planted fault that survives is a finding: learn why before you change the fault or the check.**
  - **The check may be blind.** A line left out of a stamped block was not reported. Planted on another net the test passed, and that hid that 46 of
    the block's 56 connection points were checked by nothing. A reviewer found it by reading the result file against the script's date.
  - **The check may accept nearly anything.** One line with "and" and "or" asked a log for a message with a 30 in it, or for one with a 2 among its
    first letters, and "21 messages" has that. Ask for the whole message. The strict check then showed that the message itself made no sense: "21
    messages a second, and there is room for 21". (a private radio project, 2026-12-31; simulated)
  - **The fault may sit where it does nothing.** A changed default of a parameter had no effect, because the parent overrides it. (Verilator 5.053)
  - **The change may break no rule.** A guard counter one clock shorter passed its proof, because the design waits one clock more than the rule asks;
    two clocks shorter was noticed. (SBY 0.70)
  - **It may be too weak.** Three of eight vias missing left 0.03 A in each, and a cut in a pour was bridged by a capacitor's land. Work out by hand that
    the planted fault breaks the rule.
  - **It may miss its moment.** One came 1.5 ms into a slot whose burst was over after 0.7 ms, so "three faults in a row" were none. Comparing the counters
    showed it.
  - **No input may be able to show it.** The term "at least one symbol" was already contained in "the packet fits". It was taken out.
  - **Two guards for one rule hide each other.** Taking either out changed nothing, so neither was tested. Keep the one that asks the part itself.
  - **Two ways for one message hide each other as well.** A dead detector was told by radio and by the computer beside it, and taking either out
    changed nothing. The test now loses one of the two for a while. (a private radio project, 2026-12-31; simulated)
  - **It may look harmless, and point at a real fault.** Leaving out a step for two listening receivers changed nothing in any test. Asking why led to
    a test that switches such a receiver off at that moment, and it came back with the old secret and stayed deaf: a fault that had been there since
    the first version. (a private radio project, 2026-12-31; simulated)
  (a private radio project, 2026-12-30) Do not plant another fault until the first is understood.
- **Give the test of a rule a way to break the rule.** A limit on transmit time, 500 ms in any second, was never reached by normal traffic (47 % of
  it), so its test would have passed without the rule. It got a second user. With the rule taken out it now fails at 684 ms. (a private radio project,
  2026-12-30; simulated)
  **A rule that the present data cannot break is untested, too.** "The mean never above the top level" could not fail with that day's table, because
  the peaks bind first. Tables made up for the test, lowered in their owner's way but further, try it. (a private radio project, 2026-12-31;
  simulated)
  One such table, with means below the real one's lowest entry, showed at once that the program would have driven the amplifier with that entry there.
  (a private radio project, 2026-12-31; simulated)
  **List the rules with the function that keeps each and the test that breaks it.** Written for a page, such a table showed a rule that the program
  had kept all along and that no test named: taking it out changed nothing. (a private radio project, 2026-12-31)
- **Make each forbidden value the only thing wrong with its test case.** The case "mode 9 does not exist" was also too long for its symbols, so a
  receiver that believed mode 9 refused it all the same and passed. Planting that fault showed it, and showed as well that nobody had ever sent a
  wrong checksum. (a private radio project, 2026-12-30; simulated)
- **A sweep that never fails shows nothing: go on until it breaks.** A radio's reach was swept to 50 km and everything arrived; the limit showed only
  at 67.5 km. (a private radio project, 2026-12-30; simulated)
  **Sweep what the author held fixed, too.** A rule that takes bad things out of use worked in all of its author's scenarios, and in each of them the
  fault had the same strength. With 10 dB more the rule took out good ones. The author of the program at the other end found it, who had not written
  the rule. (a private radio project, 2026-12-31; simulated)
- **A new test's first differences are usually the test's own.** Of the first 13 errors that one reported, all 13 were wrong offsets and wrong expectations
  in the test. Look there first, and do not touch the program under test until the cause has a name. (a private radio project, 2026-12-30)
