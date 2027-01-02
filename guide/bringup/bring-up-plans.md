# Bring-up plans and the table of tests

## Bring-up plans and documents

- **Before the step that joins two boards of one kind, ask what must differ between them** (ECP5-white-rabbit,
  2026-12-24). Both would wake with the firmware's default Ethernet address; a PTP clock's identity is made from it, and
  a port throws away a frame that carries its own identity. The pair would not have locked, and the simulated pair hid
  it because its start-up script set two addresses. The step now begins with `mac set` on one board.

- **A bring-up plan belongs to one netlist: when the netlist changes, walk every step again on the new one.** A list of
  differences at the top is not enough, because whoever writes it lists what they remember. DroneChirp-TXR's plan was written on
  one revision and carried to the next with ten such lines. A fresh reader with the netlist found twelve steps still on the old
  board (2026-12-24). In the new revision the two antenna jacks give out 3.2 V DC, and six steps put a VNA or a noise source on them
  without a DC block. A good board would have failed five steps: its gain is 3.4 dB lower because a splitter came on board, its
  lanes are matched where the old ones stood 45 ps apart, and two regulators moved ahead of the current shunt.
  Ask of every jack a step touches: can DC come out of it now, in every state?
  Ask the same of every light: the HEAT light had moved from a firmware pin to the heaters' arm line, so it is lit with the heaters
  off, and the plan still read it as "heating". And of every current limit: one heater had moved to the other supply, where no step looked.
  **Let a script hold the plan to the netlist, like a drawing.** The script that wrote one plan's new steps named two pull-ups of other lines in its
  first version. Each part that a step names stands in a list now, with the line that is meant, and the list is compared with the netlist. (a private
  radio project, 2026-12-31; computed)
  **When a figure changes, its pass limits in the plan change too.** A heat rule had been computed with a typical part, and so had two limits of a
  bench measurement that stood in the plan. (a private radio project, 2026-12-31; computed)

- **A picture beside every place a bring-up step names** (Jason, 2026-10-10: "include a
  thumbnail around the 3D render so that I can easily find the reference on a crowded
  board, which sits on a crowded desk. Double check that the reference is actually next
  to the component or probe point you want me to probe.") Cut each from the board's own
  3D render (`kicad-cli pcb render --side top --quality high`; the opaque area, alpha
  over 128, is exactly the board, so board mm map straight to pixels): a small whole
  board with a red box, the zoom beside it, the part or pin circled and the words the
  board prints for it boxed, drawn the way the board sits on the bench. Generate them in
  the build from a list of (designator, pad, printed words), and fail the build unless
  each spot's words are beside it AND nearer it, from the words' centre, than any other
  part of its kind (another test point, U.FL, jack, pin of the same header). GPSDO's
  `gen/handbook_figs.py`: the first run found a test point whose letter had silently
  stopped printing when its net was renamed.
- **Read the DNP flag before saying what is fitted.**
  - A part drawn on the schematic is not a part on the board.
  - GPSDO's pps jacks draw a 51 Ω terminator, marked DNP. Round 44 called the
    inputs terminated and dropped a test that works.
  - `excluded_from_assembly.csv` answers the question in one grep (GPSDO r45).
- **Bring-up order** in a `HANDBOOK.md`: current-limited bench supply first, then each
  rail, then the programmer, then the first firmware, then the interfaces (ECP5 §4, GPSDO
  P39).
  **Connect first, then switch the supply on**, at every step that joins a supply to a board. The supply's current limit does not hold back its own
  output capacitor, and [a live plug can turn an input switch on](../power/fuses-and-limits.md#fail-safe-enables-and-cut-offs) before the board's
  control circuit has its supply. (a private radio project, 2026-12-31; simulated)
- **Every step gives the supply's current limit, one with which a good board starts, and says when it changes.** A plan began at 0.3 A. The board's
  input controller alone charges its capacitors with 275 to 395 mA (TPS2373), and the converter behind it then takes some 0.54 A at 48 V to charge 280
  uF to 50 V in 30 ms: a good board would have pulsed, or looked dead. A later step asked for 1.5 A at 50 V, some 1.7 A at 48 V, while the supply
  still stood at the 0.6 A of two steps before. Work out the most that each step takes, its start included, from the data sheets. (a private radio
  project, 2026-12-31; from data sheets and sums, the board's behaviour inferred; found in review)
  **It is a figure with two sides:** above the most that a good board takes, and below what the protection behind it bears. The step then said 0.8 A,
  and a second reader's sums agreed. Both had left out the computer module, which may start at the same moment: 0.91 A. It says 1.2 A now. (a private
  radio project, 2026-12-31; computed)
- **Calibrate a protection before the first step that relies on it.** A bring-up plan sent an amplifier's first 16 W in step 9 and calibrated the
  reflected-power trip in step 10. Until then the trip could stand anywhere within ±10 dB, on some boards above anything the amplifier can send, where
  a loose connector never trips it. Calibrate at low power, into a load and then into an open jack, and send full power after that. For each step ask
  which protection it counts on, and which earlier step has seen that one trip. (a private radio project, 2026-12-31; found in review)
  - **Calibrate at a sixteenth of the power: all voltages are then a quarter.** Set the trip there, prove it with an open jack, and only then go up.
    (a private radio project, 2026-12-31; computed)
  - **Set a reflected-power trip by what the forward detector shows, not by the table of drive levels.** That table holds for 50 ohm. Into an open
    jack the amplifier sends another power, by a sum some -2.5 to +3.5 dB, so a good board could fail the step. Take the known load as the reference,
    and the mean of several channels, because at full reflection the coupler's own error is over 1 dB either way. (a private radio project,
    2026-12-31; inferred, with an assumed reflection at the amplifier's output; found by a third reader)
  - **Say it at the head of the list: the power goes only as far as the protection already seen to act.** Then nobody swaps two steps to save time. (a
    private radio project, 2026-12-31)
  - **Prove a trip by moving its threshold, not by more power.** The spread of detector and coupler puts one board's trip on reflected power anywhere
    within 9 dB, from the earliest to the latest good board. Any one level is too low for some boards and needlessly hard on others. A resistor across
    the lower half of the reference divider brings the trip 11 dB down. Now every good board must trip at a harmless level, which proves coupler,
    detector, comparator, latch and switch. A voltmeter reads the threshold itself. (a private radio project, 2026-12-31; computed)
  - **Give the person a way to pull a fault line by hand, through 100 ohm.** When the sensor's own test fails, it tells the sensor from what hangs
    behind it. On the wrong pad it draws 33 mA from 3.3 V and shorts nothing. (a private radio project, 2026-12-31; computed)
  - **When a program begins to keep a rule, add the step that tries it.** "The program does it now" is a reason for one more test and not for one
    less. A wrong number in a board's memory and a warm plate show within an hour whether two rules on heat hold. (a private radio project,
    2026-12-31; not tried on a board)
- **A test of a protection must fail when the protection is missing: ask what else would light the same lamp.** A step was to show that a diode takes
  an alarm to an amplifier's enable. With the diode's joint open, the alarm still stops the converter, the voltage sags, and a second monitor lights
  the same lamp 10 ms later. The eye cannot tell; an oscilloscope on both lines can. The same step could also fail on a good board, because it crossed
  the thermostat's two limits ([their order](../firmware/stored-state-and-limits.md#limits-and-budgets-in-a-program)). (a private radio project,
  2026-12-31; found by a second reader)
  **Ask of every test which faults it cannot see.** A first step shows with an ohmmeter that a jack's shield touches nothing. Two of the four lands
  that reach under that shield go to ground only through a capacitor, so a touch there reads "open" as well. Name the pins to measure against, one by
  one. (a private radio project, 2026-12-31; found by a second reader)
  The step names those pins now. (a private radio project, 2026-12-31; read)
  **And ask for how long the eye has its sign.** Hardware lit a red lamp. The program saw the fault within 2 ms and switched the amplifier's enable
  off, and that cleared the latch and the lamp: nobody would have seen it. The bench command stops the signal now and leaves the enable up for 10 s or
  until a key. Where no such cure exists the step names the program's words, or a pin. (a private radio project, 2026-12-31; simulated)
  **Try each of two guards alone.** While the faster one runs, the watchdog behind it can be dead and the lines still fall in time. The step says
  which of them has to be off. (a private radio project, 2026-12-31; read)
- **Say exactly what to buy and what plugs where** (GPiBridge `BRINGUP.md`). Name the
  probe and its cables, give each stage's connections and what the agent does then, and
  start with a partner both ends of which are scriptable: a Prologix in device mode for a
  GPIB board. Jason asked "what do I buy, and how do I connect it" before anything was
  built.
  **Look up the thing that a step borrows.** A step compared a board's receiver at 905 MHz with a bought evaluation kit, and the kit on the order list
  is made for 490. It would have blamed the board or the kit for a mismatch made on the bench. (a private radio project, 2026-12-31; read)
- **A bring-up plan is a table from the dead-on-arrival list to the stage that retires each risk**
  (CostasLink `BRINGUP.md`, 2026-10-09): stages in order, each with its connections, measurement,
  pass condition and what to do if it fails, and a last table that says which stage answers which DOA
  item and what the fallback is.  An accessory from AliExpress has a spec table on its page or none
  at all (the 5.8 GHz "SAW + LNA" module had none): write the assumed numbers into the budget as
  assumptions, and make measuring them a step of the plan.  An external PA with 40 dB of gain wants a
  pad on its input: the board's +10 dBm would drive it 17 dB into compression.
  - **And measure them on a VNA before the board arrives, if one is within reach** (CostasLink Prompt 42,
    2026-10-24, the boards in transit): the "SAW + LNA" module assumed at 15 dB measured 29, the "40 dB" PA 46,
    the 10 m cables 10 dB each at 5.8 GHz where the budget had 5 dB of LMR-200, and two of four grid antennas had
    their feeds turned against their bars.  Each changed a step of the plan (the PA's pad, the frequency plan,
    where the amplifiers sit).  Two antennas measured as a pair give the board a link whose loss and delay are
    known to a dB and 0.1 ns before it is powered: calibrate the receiver's level scale against that, not a
    generator.  Measure the fixture (the pad chain with no device) before every de-embedded campaign, check a
    recalled calibration on a thru after a power cycle (S21 against S12), and let the plan quote the `.s2p`
    files by name: the pads' values are files too.
- **List what a power cycle takes away, and give the software one command that puts it back with the cables in.** A timing board's plan asked for ten power
  cycles: "does the output come back to the same place?" Its bring-up had measured the delay lines' best taps, set the DAC's range and the expanders' directions,
  and could run only with every jack open. After a power cycle the taps were at 0, a threshold asked at 1.0 V came out wrong, and measuring the taps anew could land 25 ps
  beside: the test would have shown moves of its own making. Now bring-up keeps what it measured in a file by the board's address, and `prepare` sets that again, never a
  new measurement. Found by asking what the procedure's third line would meet. (ECP5-white-rabbit, 2026-12-24; simulated, never on hardware)
- **Two boards that both stamp and send can measure each other: cross two equal cables and take half the difference.** The cables' delay drops out, no instrument
  is needed, and a log says whether a power cycle moved anything. The boards' own delays stay in as a constant, so read changes, not sizes. (ECP5-white-rabbit,
  2026-12-24, `software/wrpair.py`; tested on two simulated boards)

- **A test between two boards must first prove that the cables cross.** Two boards time-stamp each other's pulse to see how far apart their clocks are. With each cable
  plugged back into its own board the answer is "0.0 ns apart, locked", for any two clocks. Silence one board's output: the other's input must stop, and its own must go
  on. (ECP5-white-rabbit `software/wrpair.py`, found in review, 2026-12-24)
- **Let a fresh reader walk the bring-up plan with a perfect board in mind, reading what each program really does, before the boards exist.** Eleven faults came out of a
  plan and tools whose own tests all passed: a step that a good board fails, three checks that a bad one passes, a command that does not parse as printed.
  A simulated board written by the tools' author shares the author's beliefs. (the same, 2026-12-24)
  **So let each level in the simulated board name the computation it comes from, and never the program under test.** A guard against overload read a log detector and took it for the line. The detector hangs on that line
  by 1 kohm into 51 ohm, 26 dB down, and the simulated board had the same mistake, so the guard's test passed; on a real board it would have let 20 dB too much through. Two more errors of 10 dB, one each way, hid each other at
  the converter. With the levels taken from the copper as laid, a good board failed another step at once. (CostasLink-FMC, 2026-12-29; computed and simulated)
  The transmitter's level had been missed in that round, 10 dB too weak; put right hours later, it made a good board fail the self-test: go through all of the levels, not the one that caught you.
  **The same for a logic pattern: take "what the lines say at rest" from the netlist.** Four of eight comparators watched the negative leg of a pair. A module that waits for the lines to leave their rest pattern had that pattern wrong,
  and simulation, routed simulation and a run on a real FPGA all passed, each fed with the module's own belief. On the card it would never have answered. (the same day)
  Three more came out of a module's plan by asking the netlist about each line: the antenna jack's pin was "open or a short" where a coil to ground makes it always a short; four I2C chips were to answer on the bench,
  and their pull-ups are the host's; a probe was sent to a coil of another stage. (RabbitEars, 2026-12-26)
  **Read the source of a bench command before a step names it.** The order of two lines in it, amplifier on and then signal, decides whether a
  settling time can be seen at all. (a private radio project, 2026-12-31; read)
  - To see how fast an amplifier settles the signal stands first and the enable comes after it, the other way round than at work. Let the edge repeat,
    1 ms in every 20, so that an oscilloscope can average.
  - A test of the first moments after a change must be as quick as the device at work, or it proves nothing about them. The first version of one
    waited 900 us where the radio has some 540.
  - Read how the program starts, too. Two steps needed one that ends at once on the bench supply, and a third needed a rule that the page described
    and nobody had written.
  - Let a script hold the steps to the source: the commands, the values that they accept, the words that they print. One step waited for a sentence
    that the program puts together from three pieces.
  (a private radio project, 2026-12-31; read and simulated)
- **Write a bring-up plan as data, with what each step puts on the bench, takes off and reads, and let a script walk it.** No drawing shows what
  stands on the bench from one step to the next. 15 of the 21 steps of one plan, which reviewers had read twice, were wrong in some way: a reading
  that could not be there yet, a stand-in that nobody took off, a program that does not start without a later part. Six steps that are good side by
  side can still hide a resistor that was never moved back. The walk takes some 60 lines of Python, and both authors who wrote one found such faults
  only then. (a private radio project, 2026-12-31; computed, nothing built)
  - **Name a stand-in for everything that is not there yet, and say what it stands for.** A wire with 1 kohm asks to send, 10 kohm say "ready". So an
    interlock is tested before there is a program or an amplifier, and the list of stand-ins is also the list of what must be off the board before the
    first amplifier goes on.
  - **Draw the bench from the same data,** a row for each thing and a column for each step. It shows at a glance that no stand-in reaches the steps
    with an amplifier.
  - **When a step bridges a protection, write the order in which it is undone, and why.** An ammeter across an open supply switch comes off before the
    fault that keeps the supply low is taken away. The other way round the full 11.3 V go through the meter, past the switch.
  - **A program that ends with "everything is off" also undoes what hands have set.** The next step then begins in another state than the list says.
    Write down what has to be set again. (a private radio project, 2026-12-31; read)
- **For each thing that a step reads, write what must be true before it can be read.** A 50 V plug stands behind two enables, a fault line is low
  while nothing is plugged in, a bank of filters rests shut: on each of them a good board fails the test. A table "reading, and what it needs" finds
  them all. (a private radio project, 2026-12-31; read in the netlist)
  - **A scan of an I2C bus does not see a chip that sleeps.** A secure element such as the ATECC608 answers only after its data line was low for 60 us
    and 1.5 ms have passed. To a plain scan a good board looks as if the chip were missing. (a private radio project, 2026-12-31; from the data sheet)
  - **A plug without a load keeps its voltage.** 2.2 uF and a meter of 1 Mohm hold 50 V for seconds. A test of a switch-off needs a load, and the time
    belongs in the pass figure. (a private radio project, 2026-12-31; computed)
  - **A radio that hops is on a given channel only now and then.** "Power on three channels of each band" sounds complete until somebody asks which
    instrument tells one channel from the next. A power meter shows a mean over all of them. An analyser that stands on one frequency sees the radio
    come by: every ten seconds under full load, every few minutes when it is idle. Write the instrument and the waiting time into the step, and look
    whether the radio can reach the channel at all: two of twelve it could not. (a private radio project, 2026-12-31; computed)
  - **Ask the same of each command: what must already be in the board, and which earlier step put it there?** Stored keys, the time, a place in
    another unit's list. One step erased keys that no step had loaded. Another gave a command that only a registered unit accepts, and no step before
    it had registered one. Now the one loads made-up keys first, and the other uses a command that needs no registration. (a private radio project,
    2027-01-01; found by a fresh reader, not tried on a board)

- **A path that is too fast for the bench can time itself.** Lead its output back to its input, invert once on the way, and count: half the period is once round. Leave out one
  part at a time (one comparator, one output pair) and the late one shows. Put the counter and the inverting table into the first bitstream; it costs a cable. A threshold off the middle moves the two
  edges opposite ways, and their mean stays. (CostasLink-FMC, 2026-12-29: 12 ns, the method's own error 2 to 3 ps; simulated only)
- **Merge the test lists of a system's boards into one plan while the boards are being drawn.** Six lists by six authors were each complete for their
  own board. As one plan of 92 steps they showed that several steps need a bench program that nobody had been asked to write: the production program
  cannot switch an amplifier on without a signal, on purpose, and its console has no command for it. (a private radio project, 2026-12-31; found while
  writing, nothing built)
  **Let somebody do it who wrote none of the lists,** ask for every disagreement with both places and line numbers, and forbid any choice between
  them. In an afternoon that agent found what no review of a single piece had: three steps that let an antenna radiate outside a chamber, against the
  project's first rule, and a pull-up of 4.7 kohm on one page that is 2.2 kohm on the board. (a private radio project, 2026-12-31; read)
  **Then go through every connector, and every way in and out that a user has, and ask which step touches it.** A merged plan inherits what all its
  lists left out. The 92 steps tried the boards, the signal and the programs, and stopped where somebody else's cable begins. Three plugs of one
  board, two ways of a user's data from end to end, and a second computer on the network cable had no step. A table in the plan now names the six,
  what the steps do try of each, and what a first step would need. (a private radio project, 2027-01-01; read)
- **Every "expect" has a number, or the words "no figure, write it down".** Of 92 steps about one in five had no limit for a part of what it measures,
  and such a measurement cannot fail. The computed value is no limit either: say how far a good board may be off, tolerances included. Name the kind
  of instrument too: one list asked a plain network analyser for a noise figure. (a private radio project, 2026-12-31; read)
  **Writing the tolerances down finds the wrong steps.** On one board's own list of 18 steps 6 could not have been judged by a stranger ("no short"),
  and three more were wrong. An ohmmeter test failed every good board, because a depletion-mode transistor conducts while its gate has no voltage. A
  bias step left out the second enable line. And a detector of reflected power was to be calibrated into a good load, from which nothing comes back;
  a second board's list had the same step. Use the open jack, below the earliest trip. (a private radio project, 2026-12-31; found by the boards'
  authors, nothing built)
  **A tolerance is a claim about good boards: take it from the data sheets of the parts in the way.** "Within 1 dB" for a receive gain sounded careful
  and would have failed good boards, for one amplifier alone may lie 1.5 dB below its typical gain or 1.8 above. (a private radio project, 2026-12-31;
  read)
  **Write the range that a good board may show, with every part at the edge of its sheet, and the expected value beside it.** "Less than 40 mA" stood
  where the parts' limits add up to 49, "5.5 W" where they give 7.9, and "about 27 dBm" where a good board gives 22 to 30. By the old words a good
  board would have been sent to repair. Compute both ends from the design's own model. The price is that a board at the very edge passes. (a private
  radio project, 2026-12-31; computed)
  **That range must fit under every limit that protects the board; where it does not, the design is wrong and not the board.** As long as a step said
  "about 0.4 A", nobody saw that a heat rule had been computed with a typical current ([the worst part that is still
  good](../power/fuses-and-limits.md#limits-beside-limits)). (a private radio project, 2026-12-31; computed)
  **Let a script write the table of steps from the result files, and refuse what must not be missing:** a step with neither a figure nor those words;
  a figure in amperes at or above the supply's limit that then holds; a limit without the most that a good board takes; a step that moves a part and
  does not say that it goes back. The faulty old step is its planted fault. Both bounds of a tolerance come from one function, which the pages and the
  pin file read as well: two other places still said "within a third" after the step had changed. (a private radio project, 2026-12-31; Python 3)
  **Say of each figure in that script whether it is computed, decided or read, and refuse typed digits in the column of pass figures.** The refusal
  found an old "0.2 V" that was true for another state of the board. And quote a published figure as it is published, with the margin beside it: 41.43
  dBm, rounded outwards, was "41.5" in a step and 41.4 in the table of numbers, and a reader took the two for different results. (a private radio
  project, 2026-12-31; Python 3)
- **A step's limit is for the quantity that the instrument or the command prints.** One page gave 350 us for a radio chip's change of frequency, a
  parameter of the simulation that comes on top of the data sheet's own times. The bench command printed 68 us, another stretch of the same change,
  and a third page compared the 350 with a computed 117. All three were right, and nobody could have passed or failed a board. Say beside every time
  from which event to which it runs. The command prints the whole change now, a test runs the same function in the simulator at the limit, and that
  sum, 613 us, is what the step compares with. (a private radio project, 2026-12-31; simulated, found by the author of a test plan)
  A time without its starting moment cannot be tested at all. "No loss after 300 us" stood in a table of requirements, and nobody had written after
  what. (a private radio project, 2026-12-31; read)
  **Say as well what the program does between the typed word and the thing to be measured.** One that looks for a cooling plate before each command
  switches the amplifier on and off a thousand times in 20 s. A voltmeter and an oscilloscope showed that first, and a good board looked as if its
  interlock had failed. Each step has a sentence on it now, and a script asks for it. (a private radio project, 2026-12-31; read beside the program)
- **A heat test names what makes the heat, and its limit is for the load that is really there.** Two hours in a closed box were judged by figures for
  an amplifier that sends half of every second. The program that runs in that step sends 19.8 % of the time at most, and 2.9 % while nobody is there
  to answer it: a box nearly three times as bad as computed would have passed. Try the step's load in the simulator, let the step read the share that
  was really sent, and give the limit for that share. (a private radio project, 2026-12-31; simulated, found by the author of a test plan)
- **A safety rule stands in the step and not only on the front page.** "In cables or in a shielded chamber" was a project's rule, and single steps on
  three pages said "toward open space", "or on a frequency you may use", or nothing. A step is read alone, by somebody with a cable in the hand. (a
  private radio project, 2026-12-31; read)

## The table of tests

- **One table of tests, read by everything** (`guide/build-system/`'s one source of truth, at the bench). Each test names its
  jacks, its stimulus, its model and its limits; the cards, the measuring tool, the pictures and the rehearsal are all
  made from it. A jack that does not exist, or a visit that needs more channels than the bench has, fails a test on the
  PC instead of confusing a person at the bench (three cross-tile jack names were wrong in the first draft). (AMOD and RF-MOD bring-up plan, 2026-11-15)
- **Give every jack its limits as data, beside the table of tests.** For each jack: direction, coupling, impedance,
  any DC it carries, the most it may be driven with, the most it puts out, and whether it may be left open. A person
  reads these in a handbook. A tool that chooses the cabling (a switch matrix, a route picked by software) cannot,
  and a wrong route costs a part. Found in one afternoon across five boards' documents, each in a different file:
  - an antenna jack that carries 3.3 V DC for an active antenna (AMOD's IQ-MOD q8);
  - an output that must be "never open, never a tee" (PhMOD h2);
  - an LNA that "dies at +1 dBm", on a board whose transmitter makes +15.2 dBm at 3 GHz (CostasLink rev A);
  - antenna jacks whose bias tees can put 10 to 15 V DC on them (CostasLink-FMC's `README.md`);
  - inputs of 50 ohm, 1 k and 10 k, with the value printed beside only some (AMOD `REVB.md` 3.1).

  Derive each limit from the parts behind the jack, as the silk's limit labels are (`guide/silkscreen/`). The
  generator writes one file (`bringup/jacks.json`), and the silk labels, the handbook's table and the bench tool read
  it. GPSDO's `gateware/board/bench_wiring.csv` has the columns for the cable's side (instrument, channel, node,
  coupling, range). (planning a bench switch matrix, 2026-12-22; from planning, not yet built into a board)
- **Working each block's expected numbers out of its netlist is a design review; do it before the order.** (AMOD and RF-MOD bring-up plan, 2026-11-15)
  - Writing the 555 tile's test found that its CV jack, DC-coupled to the control pin through 2.2 k with a 51 ohm
    termination to ground, drags the thresholds down: the tile will not run at the frequency its silkscreen prints.
    The oscillator tile's "at 0 V" turned out to mean "with a source holding the jack at 0 V". Both were found three
    weeks after the boards were ordered.
  - **So: the bench's test table is an order gate**, as the first firmware is (`guide/firmware/`, "Firmware before ordering"). For each block: what goes
    in, what comes out, from which parts, within what limits.
  - **A terminated control input is a load on what it controls.** For every DC-coupled input, work out the node with
    the jack open, with a 50 ohm source at 0 V, and with a high-impedance source.
  - **Print each input's resistance beside its jack.** A generator set "into 50 ohm" puts twice its setting on a jack
    that is not terminated.
- **Before ordering, record silence on a board that already has the chip you doubt.** Does an Ethernet chip's own converter, which follows no clock of the design, stand among a radar's echoes? A finished board with the same chip and converters,
  its outputs playing nothing, answered in two minutes: 7,350 records of 1 ms, spectra averaged, floor -110.5 dB of full scale in 1 kHz, a line visible from -119. Compare each line with the noise the new front end will bring, not with the
  floor. Then ask whose a line is by switching off one suspect: held in reset, that chip was cleared of one line of two. (DroneSAR on ECP5-2ADC-2DAC, 2026-12-29; another layout, so it bounds the risk and does not end it)
- **Put the bench's own test signal through the filters on paper first.** An FMCW radar's first test is a cable as its target. Its receivers have a high-pass filter at 90 kHz to silence near
  things, and 20 m of coax beat at 21 kHz: 26 dB down, which looks like a dead receiver. The plan now sweeps five times faster for that test, and a simulation of the synthesizer's loop
  shows that it can. In the same way a 50 ohm analyzer on a jack made for a high impedance reads 6.6 dB low; write the expected reading, not the expected level. (DroneSAR-C, `docs/BRINGUP.md`, 2026-12-24)
  **Add up what arrives: source, amplifier or not, attenuators.** One step put -48 dBm on a detector that shows nothing below -20. A program's printed
  example sent -9.5 dBm through 120 dB, and the packet needs -107. A reader who added up the attenuators of the order list saw it. Every example
  stands beside a table "weakest signal, attenuation, level to set" now. (a private radio project, 2026-12-31; computed)
- **Every connector gets a test before the order, not a line saying "later gateware".** This board's first plan left
  HDMI, the second USB port, the microSD socket and the Ethernet data lines untested. Writing those tests took an
  evening and found two things the order could have used: the generated constraints pull the USB lines up inside the FPGA,
  and no one had checked which pins take a DDR register (the one bank that does not was found by the first gateware,
  after the order). (ECP5-2ADC-2DAC bring-up plan, 2026-11-15)
  - **Small tests are enough:** a card answers in SPI mode over four of its lines; a USB port is proven electrically by
    asserting the pull-up and watching the host's reset and packets on both lines, with no USB core; a monitor's
    EDID reads over two bit-banged pins; frames written by the PC go out and come back through the PHY's loopback
    with their CRC checked in hardware.
- **A test runs where its part is in specification, and the plan names the supply it runs from.** A pin audit found
  three motor and coil drivers below their minimum supply on USB alone (a Schottky's drop from 5 V). The bring-up's
  tests of those tiles had been written for USB alone too, so a pass or a fail would have said nothing. Write each
  test's supply into the test (here a second supply output on the barrel jack, set by the tool only for that test and
  returned to 0 V), and read the rails again with every tile on, where a shared inverter is loaded hardest. (2026-11-16)
  **A test of one supply needs the other one out.** "The same from USB" with the battery still in runs from the battery, and shows nothing about USB.
  With USB in as well a tripped bench supply goes unnoticed, for the board falls back to USB. Let the board say which one feeds it. (a private radio
  project, 2026-12-31; read in the circuit)
- **A receiver cannot count what it never heard: in a test of losses the listener starts first, and the sender's count decides.** The listener knows
  only of the gaps between the packets that it heard. At the edge of its sensitivity the losses at both ends stay unseen. Let each packet carry its
  number and how many there will be, and print what is missing before the first and behind the last. (a private radio project, 2026-12-31; simulated)
- **Step one channel at a time, with the other at rest, as well as both together.** A two-channel converter whose references pulled on each other passed its line test at 1.7 codes, because the
  test stepped both channels at once; with one at rest it bent by 13 to 14 codes. For five weeks the bent readings passed for damage from a slip at the bench, since only
  they had the second channel idle. (ECP5-2ADC-2DAC board A, `bench.py`'s `dc_transfer`, corrected 2026-12-25)
