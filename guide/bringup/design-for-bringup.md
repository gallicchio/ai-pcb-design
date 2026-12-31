# Designing a board to be brought up

## Design for test and remote control

- **Remote first: anything a jumper, a DNP option or a re-cabling would set, set it from software instead** (Jason,
  2026-10-29: "I spend more time away from the bench than at it, and having remote control of these things is generally
  better than requiring me to come in").  CostasLink rev A's loop sign needed two jumpers moved by hand, and every test of
  its night needed a cable moved (its REVB "Quality of life" rows are the worked list).
  - **Pins are not the obstacle.** Static settings go on an I2C GPIO expander (8 outputs for under $1, no host pins) on a
    bus the board already has. Fast signals stay on the host's pins.
  - **Defaults:** an expander's outputs come up as inputs, so pull resistors give the safe or usual setting at power-up.
    The board then works with no firmware, as with a jumper.
  - **Read it back:** read the state back (the expander's input register) and log it with every measurement.
  - **Use the right switch for each kind of signal:**
    - a logic choice (a sign, a source select): a logic gate (XOR, 2:1 mux), with no resistance question at all;
    - DC and up to some 100 MHz (terminations, gain and bias resistors, a reference clock): an analog switch (1-5 ohm,
      a few pF);
    - RF (loopbacks, terminations, monitor routing): an RF switch, at 0.5-1 dB and 30-50 dB of isolation.
  - **Where a switch is a bad idea:** a jumper stays where a switch would cost what matters. For example: ahead of an LNA,
    where its loss is noise figure; in a precision reference; in a power path or a safety choice. Write the reason beside
    it.
  - **DC levels too: a monitor mux to a DVM jack** (Jason, 2026-10-29: "if it's a few dollars to analog MUX every interesting
    signal down to a few connectors for DVMs, if we don't need to monitor things simultaneously, that would have made finding
    the high resistance path into the USB plug much faster").  CostasLink rev A's 5 V input path lost 192 mohm from VBUS to
    +5V_RF (its REVB row 2), and finding which part took it meant probing by hand.
    - **What to route:** every interesting DC node.
      - each rail at its source and at its far load;
      - both sides of each part in a high-current path (fuse, FET, ferrite, connector), as Kelvin taps;
      - each bias and reference (V_MID, the DACs' outputs, the FDAs' Vocm, the comparators' thresholds);
      - each regulator's input and output.
    - **The mux:** a dual 16:1 analog mux, ideally one on I2C. For example the MAX14661 takes +-5.5 V signals on a single
      supply; check its stock at design time. A dual mux puts any two of the 16 nodes across the meter, so a drop is read
      differentially, with no ground error.
    - **Where it goes:** to a two-terminal DVM jack (banana or a 2-pin header), and to a spare channel of the board's own ADC
      for unattended logging.
    - **Why the mux's resistance doesn't matter:** a 10 Mohm meter makes its 10-100 ohm irrelevant. Its nA of leakage is also
      nothing on a low-impedance node.
    - **Nodes over the mux's range:** a precision divider ahead.
    - **Never mux a node whose leakage or capacitance matters:** a high-impedance node, a loop filter, a fast or RF node.
      Buffer it first, or leave it out.
  - **Currents too:** a current monitor on each rail that feeds a separate section, on I2C (INA226 class, a few mohm shunt). The
    bench supply's one number cannot say which section draws what, or which part is hot.
  - **For RF boards, give the board ways to test itself without hands:**
    - an internal loopback through a fixed pad, with a 50 ohm load on each port, so calibration and leak tests run any
      time;
    - each amplifier's enable on a control line;
    - a selector that routes the monitor taps to one analyzer jack and one or two scope jacks.
- **Rails at a glance.** An LED per rail, and an "in range" indication where it matters
  (GPSDO P40, REVB #6). Drive the LEDs so that they do not load a quiet rail.
- **Give the board a way to see itself.** A spare core sampling its own pins into a VCD
  is a logic analyser with no wires, and it answers "how do I probe this?" for most
  problems.
- **Let the firmware read its own rails** (GPiBridge rev A, `bringup/REVB.md` 1.2). An MCU's
  spare ADC pins cost a divider each; left unconnected, the only way to a rail is a hand on a
  probe. Route VBUS, each switched rail and the core supply to ADC pins and report them in the
  status command. Until then the chip's temperature sensor, read against the ADC's reference,
  gives the 3.3 V rail to about 5 % with no pin at all (RP2350: 0.706 V at 27 C over the rail).
- **Two of your own boards are each other's test fixture: give the firmware a raw mode**
  (GPiBridge `++t raw`, `bringup/run.py pair`). One board asserts each line alone, the other
  must read exactly that line, then the other way, in every driver mode. That walks every
  driver, receiver and connector joint of both, and names an open joint, a bridge or a
  connector turned round by contact number. A lone board's self-test sees its own receive
  paths and shorts; it cannot see the far side of its connector's joints.
- **Count the visits at design time, and design them away.** With two generator channels and four scope channels a
  twelve-tile board is four to six unattended visits; every switch a test must flip is a sitting; every output that
  ends on a terminal needs a part before it can be judged. What these boards would have saved (their `REVB.md`,
  section 2) (AMOD and RF-MOD bring-up plan, 2026-11-15):
  - a bench power header, and a way to read one tile's current (here: a hand-made USB-C lead, and a "walk" of the
    slide switches with a person present);
  - rail access on every powered board (three of the seven have none);
  - one line that turns every tile on, beside the students' slide switches;
  - a divided monitor jack on every driven output (bridges, the class-D amplifier, the phases);
  - a looped pair of host lines and a row of pads by the plug.

  **Count the steps by kind.** The finished plan for these nine boards (`bringup/VISITS.md`, counted 2026-12-22) has
  128 steps. 63 only move a cable: 29 between generator and scope, 26 network-analyzer port pairs, 8 on the spectrum
  analyzer. 12 set a DIP way or a jumper by hand, and 7 walk the slide switches. The kinds say what to design away: a
  hand setting is a switch the board should have had, and a cable move is what a bench switch matrix would take.
- **A board with converters should test itself through a few cables, and in the next revision through none.** (ECP5-2ADC-2DAC bring-up plan, 2026-11-15)
  - Three short SMA cables (DAC 1 OUT to ADC A IN, DAC 2 OUT to ADC B IN, CLK OUT to CLK IN) turned everything except
    absolute calibration into a visit that needs a supply and two USB cables: transfer line, noise, spurs, capture
    timing, cross-talk, every clock through the output buffer and the input comparator.
  - **Design for it:** an output's full scale equal to an input's (here +-1 V into 50 ohm both ways), the jacks side by
    side on one edge, a frequency counter in the FPGA on every clock input, a multiplexer that puts any clock on the
    clock output, a PHY whose loopback returns the MAC's frames.
  - **What a loop cannot say:** which half an error belongs to, and the volts. Keep one visit with a generator and a
    scope for that, and plan it after the loop has run.
  - **In the next revision the loops are switches on the board** (off at power-up), so the self-test runs in the
    enclosure with nothing plugged in.
- **A board that its USB cable also powers cannot be power-cycled from the PC.** Here the bench input and USB are
  joined by a P-FET: switch the supply off and USB takes over without a blink, and the PC's hub keeps its 5 V on. So
  the cold-boot test and the power-on scope shot need the cables pulled by hand. (ECP5-2ADC-2DAC bring-up plan, 2026-11-15)
  - **Design:** a load switch after the two inputs join, on a spare pin of the USB bridge, held on by a pull-up.
  - **Until then:** with USB out the supply's current is the witness: a board that configured itself from its flash
    draws more than a blank one.
  - **On the bench:** the powered USB hub on an outlet of a networked mains strip. The hub goes, and the board with it: 137 cold
    starts in one day, 35 s each, with nobody in the room. Look for other users of the hub before every one. (2026-12-30)
- **Test the power-up with real power-ups, by the dozen, and with a memory pattern that changes from one to the next.** An SDRAM lost the first
  write after a power-up in 2 of 37 cold starts; 126 reloads of the FPGA and hours of soak had shown nothing, because with the power on
  every row is closed already. DRAM also keeps its words through 15 s without power, so the same pattern twice running hides a lost write. The
  gateware had initialised the chip at a clock phase known to be marginal and set the right one later; with the right phase from the first edge,
  0 of 100. So give an SDRAM its final clock before PRECHARGE ALL, or initialise it again after a phase scan. (ECP5-2ADC-2DAC, 2026-12-30)
- **For the meter, give a series resistor whose drop is a lesson a loop at each end.** The bias current is 2 mV
  across the 1 k input resistor; rev A has a loop on the base side only, and the other end is a screw head. (op-amp board bring-up plan, 2026-11-15)
- **A board can measure its own analog chain, and found the slewing stage that way** (2026-11-16 night, the tutorial's
  `ets.sv`).  Every sample clock is an FPGA output, so the PLL's dynamic phase shift (0.25 ns steps at a 500 MHz VCO)
  moves the ADCs' sampling instant against a repeating DAC waveform: DAC -> cable -> ADC at an effective 4 GS/s, both
  channels at once (0.02 ns apart), with no scope.  The same night a lock box through the cable measured the loop's
  delay (14.2 samples) from its oscillation and matched 1/|1+L| within 0.1 dB.  Keep sample clocks on FPGA outputs
  that a PLL can drive, and plan bring-up tests that use the board on itself before the bench instruments. (ECP5-2ADC-2DAC board A)

## Test points and monitor taps

- **Plug in; don't solder or hold.** Jason does not want to solder wires or hold probes
  to debug. Provide labelled test points with ground clips nearby, U.FL monitor taps for
  signals worth scoping, and headers that take standard probes (ECP5 R17, GPSDO P2).
  He has many USB scopes, and wants to plug one in and walk away. So: **lots** of taps,
  on every analog node worth a look (GPSDO r45, REVB #19). And since 2026-11-07, every
  test point is a jack (next bullet but one).
- **A monitor tap's series resistor is its divider and its load** (GPSDO r45).
  - 450 Ω is a 10× probe into a 50 Ω scope, and loads the node with 500 Ω.
  - 1 kΩ is ÷21, and loads it with 1 kΩ.
  - A series capacitor keeps a biased node's DC (and keeps a 50 Ω scope from
    pulling current out of a rail).
  - **Never tap a node whose amplitude sets a timing**, such as a comparator's or
    squarer's input behind a series resistor. Plugging the scope in would move the
    thing measured. Tap the low-impedance side.
  - **Follow a tap's DC path into the scope.** A 50 Ω input, and the ADALM2000's 1 MΩ,
    are DC-coupled. GPSDO rev B first tapped each channel on the GATE side of its 10 nF
    coupling cap, where the only DC is a 1 MΩ replica bias: plugged in, the scope pulled
    the gate's bias from 1.5 V to 2 mV (50 Ω) or 0.75 V (1 MΩ) and the channel stopped
    squaring. Found while writing the bring-up on order day; moved to the SOURCE side of
    the cap, where at 10 MHz the waveform is the same and the DC lands on the 51 Ω and
    2.2 kΩ. A tap on any node whose DC is set through a high resistance needs the
    coupling cap between it and the node, or a series cap of its own.
  - U.FL is rated for 30 matings, MMCX for about 500.
- **Every test point is an MMCX jack; U.FL only where there really is no room for
  MMCX** (Jason, 2026-11-07, after the OWLternating Current rev A bench: "I hate
  soldering little wires and clipping a ground clip to one little wire and a probe clip
  to the other little wires. This is annoying, time consuming, and they keep falling
  off when unattended."). Rev A had six rail test points as pads; one had a wire soldered
  on, the hooks slid off twice, one landed on the wrong pad, and two ramps aborted on
  readings that were the hook, not the rail (`bringup/REVB.md` 1.1 there). A jack carries
  its own ground, so a probe adapter or a coax to the scope plugs in and stays. Label
  each with the net name in silk. **In the production run leave the jacks unpopulated**;
  the bare footprint is then an ordinary test pad. This supersedes the 2026-10-10 rule
  ("If they are there for brief, one off probing, they can stay as pads. If I would have
  to hold something for more than a few seconds, make them U.FL."): the hold-time test
  now only decides MMCX against U.FL where space is tight, never jack against pad.
  A strong preference, not a law (Jason, 2026-12-22; "Weigh a rule by what it records" in `AGENTS.md`): on a very tight or very
  cheap board a pad will do.
  - And anything a computer-controlled instrument will log is a jack even when a meter
    would do (CostasLink Prompt 35: the lock detects, the switch control, the log amp and
    the seven rails went from pads to U.FL / MMCX, the rails' pads kept "at least in
    addition").  A jack drawn late on its sheet gets explicit references, so no hand
    anchor moves.
- **Tap the node nothing else reaches.** GPSDO rev B's first tap per channel was on the
  input, which a tee at the channel's own SMA already shows for as long as you like. The
  edge the sampler actually takes, the squarer's output, had no access at all; the
  handbook said "The squared signal has no test point". Rev B taps it: 1 kΩ with its pad
  on the track, the U.FL 2.5 mm from the helper clock and 6 mm from the squarer's input.

- **A power limit that belongs to one board is a register with a key, and safe after every reset.** An amplifier's gain differs by 6.5 dB from part to part, so the setting that gives 250 mW on one board overdrives the next. The
  controller holds the least attenuation that a host may ask for: 14 dB down after reset, changed only by a write that carries a key, and set from that board's own measured table. A host that forgets it sends too little, never too
  much. (DroneSAR, `gateware/`, 2026-12-28; simulated)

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
  The step now says 0.8 A, and a second reader's sums agree. (a private radio project, 2026-12-31; computed)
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
- **A test of a protection must fail when the protection is missing: ask what else would light the same lamp.** A step was to show that a diode takes
  an alarm to an amplifier's enable. With the diode's joint open, the alarm still stops the converter, the voltage sags, and a second monitor lights
  the same lamp 10 ms later. The eye cannot tell; an oscilloscope on both lines can. The same step could also fail on a good board, because it crossed
  the thermostat's two limits ([their order](../firmware/stored-state-and-limits.md#limits-and-budgets-in-a-program)). (a private radio project,
  2026-12-31; found by a second reader)
  **Ask of every test which faults it cannot see.** A first step shows with an ohmmeter that a jack's shield touches nothing. Two of the four lands
  that reach under that shield go to ground only through a capacitor, so a touch there reads "open" as well. Name the pins to measure against, one by
  one. (a private radio project, 2026-12-31; found by a second reader)
  The step names those pins now. (a private radio project, 2026-12-31; read)
- **Say exactly what to buy and what plugs where** (GPiBridge `BRINGUP.md`). Name the
  probe and its cables, give each stage's connections and what the agent does then, and
  start with a partner both ends of which are scriptable: a Prologix in device mode for a
  GPIB board. Jason asked "what do I buy, and how do I connect it" before anything was
  built.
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
- **Every "expect" has a number, or the words "no figure, write it down".** Of 92 steps about one in five had no limit for a part of what it measures,
  and such a measurement cannot fail. The computed value is no limit either: say how far a good board may be off, tolerances included. Name the kind
  of instrument too: one list asked a plain network analyser for a noise figure. (a private radio project, 2026-12-31; read)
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
- **Step one channel at a time, with the other at rest, as well as both together.** A two-channel converter whose references pulled on each other passed its line test at 1.7 codes, because the
  test stepped both channels at once; with one at rest it bent by 13 to 14 codes. For five weeks the bent readings passed for damage from a slip at the bench, since only
  they had the second channel idle. (ECP5-2ADC-2DAC board A, `bench.py`'s `dc_transfer`, corrected 2026-12-25)

## The simulated bench

- **Bring the board up on a PC before it has power** (GPiBridge Prompt 12, 2026-11-15: "If there is
  any firmware for this project, write it and simulate it as best you can before connecting any
  hardware. This includes one-off things just for the bringup process."). The evening before the
  first board was plugged in found seven firmware faults, none of which the existing host tests
  could see (GPiBridge `bringup/REVB.md` section 2). What found them:
  - **Put the firmware behind a pseudo-terminal** (`firmware/test/sim_board.c`): everything above
    the vendor SDK, on a model of the chips at its pins, answering on a pty that stands for its
    USB serial port. Then the real host software runs against the real protocol code:
    lab-instrument-control's `Link` and its HP 33120A driver found that a data line over 8192
    bytes was dropped (a 16,000-point waveform is 32 kB). Test the longest message the host
    library really sends, not the longest the test author thought of.
  - **Run each bring-up step against it, with faults planted** (`pytest bringup/`): a good board
    must pass and each fault (no 5 V, a switch stuck on, an open joint, a bridge, a connector
    turned round) must fail the step that is there to catch it, by name. A step that has never
    failed in simulation will not be believed when it fails at the bench.
    **And take each step's tolerance from the data sheets' spread, not from the simulated board, which is exact.** Two steps would have failed
    a good board and stopped the bring-up: a self-test that took a 5 V rail from 4.9 V while its ADC's reference, the 3.3 V rail, may be 4 %
    high (a good rail reads 4.79 V), and one that asked a converter whose limit is good to 0.2 A to hold 0.3 A within 0.1.
    (BenchPower, second review, 2026-12-24)
    **Look at which step finds a fault, not only that one does, and at what none finds.** With the transmitter's detector open, the step that measured its 1.5 V supply
    failed first and blamed the divider: the firmware had given up and switched the supply off. Measure a switched supply in the step that switches it, and only while it is on.
    A bus without its pull-ups passed every step: the firmware sends a lost transfer again, and nothing said so. A recovery that heals by itself needs a counter that the console shows.
    Name in the plan the faults that the day cannot see. (HertzToHeart `bringup/rehearse.py`, 25 emulated boards, 2026-12-26)
  - **Several simulated boards on one simulated cable, counting bus fights.** Two adapters,
    both started by USB, drove IFC against each other before the test had begun: the firmware
    now looks for another controller before it takes the bus. Count every moment two drivers
    oppose on a line, and require zero.
  - **Assert "nothing was touched" as well as "the right thing happened".** The check "this
    board asserted no line while it looked" found that the pads' pull-downs made a listening
    SN75161B assert NRFD, NDAC and SRQ for the moment its 5 V came up. Order pulls and power
    switches so that a powered receiver never sees a floating or wrong-way input.
  - **Read every early-return path of a function that drives pins.** `gpib_serial_poll()`
    skipped its transfer with the bus off, then ran the lines that end one, into unpowered
    chips. Plant the bug back to prove the new test sees it (376 breaches).
- **The first bugs a board finds are in the code no simulator runs** (GPiBridge A1, 2026-11-16). Every
  protocol, pin and bring-up step had run against the firmware on a PC; the board's first morning
  found two bugs, both in `main.c`'s start-up, watchdog and flash code, which the simulator stubbed.
  List the unsimulated code in the firmware's README, and give each of its paths a bench check that
  runs on day one: a setting written and read back across a reboot **from a fresh power-up**, three
  deliberate reboots in a row, and the crash failsafe made to fire on purpose (`++t crash`).
- **Rehearse the whole bring-up on a simulated bench before a board is touched.** (AMOD and RF-MOD bring-up plan, 2026-11-15)
  - Each tile is its own model; the simulated scope has eight bits, clips and has noise, so the autoranging and the
    fits are exercised too. A good board must pass everything, and boards broken on purpose (a dead tile, half the
    gain, a shifted resonance, two cables swapped, a silent host) must fail the right tests.
  - What it found here: an edge detector that counted a noisy edge several times (use hysteresis), a delay estimate
    that failed on a ringing step (correlate the waveforms instead of timing one crossing), and a planted fault that
    could not show (swapping two channels that carry the same signal).
  - It cannot show that the models are right. Say so in the plan.
  - **Ask once for every sentence that a result can lead to.** A bench program for radio boards ran on an invented board with known faults, with only
    its lowest layer replaced. It found events at the edge of a recording that were never counted. A stand-in for the driver that stops when the
    serial port is not its own showed that one radio could not have been set while the other was running. (NumPy 2.3; a private radio project,
    2026-12-30; simulated)
- **Run the bench procedures against the RTL, live.** The driver that will talk to the board talks to the simulator
  through two named pipes (`guide/bringup/`), and the procedures run on top of it, branching on what they read. (ECP5-2ADC-2DAC bring-up plan, 2026-11-15)
  - **The transport owns time:** its `sleep()` shortens every wait by one factor and its `time()` runs that much
    faster, so timeouts keep their meaning; the counters' gate is a parameter.
  - **The bench is knobs:** which source each input's cable comes from, the jumpers, a card, a host, a monitor, a
    link. Models of what sits on each connector need only the behaviour the test relies on, but that part true (a card's
    CRC-16, a host that resets the bus, a PHY on its own clock).
  - **What the first run found:** a frequency counter's first gate after a clock is switched straddles the switch
    (read the second); a detached USB port with a host's pull-downs is "both lines low" too (zero the reset timer after
    attaching); resynchronising a serial protocol means discarding what the board already sent.
- **Play the plan's own calls through the driver into the RTL.** The bring-up's test table lists every call it will
  make on the host. A test makes each of them, in order, through the real driver into the simulated FPGA with a model
  of that board's tile plugged in. It proves the plan, the driver and the gateware agree before a board is there; it
  took two minutes to run and an hour to have. (ECP5-2ADC-2DAC bring-up plan, 2026-11-15)
- **Tooling:** (op-amp board bring-up plan, 2026-11-15)
  - A Python signal handler that raises does nothing while a ctypes library (ngspice) holds the thread, and the
    exception is swallowed if it lands in one of the library's callbacks: `timeout` did not stop a stuck simulated
    run. Use `timeout -s KILL` on rehearsals, and install the "supply off on SIGTERM" handler for real benches only.
  - A slow scope sweep of a circuit that rings at megahertz costs a transient simulation millions of steps. The
    simulated scope simulates 100 us finely and samples that repeatedly; the real scope aliases it anyway.
  - A scope trace that is flat must not be zoomed into its own noise by an autoranging loop, and a DC level can be
    cancelled by the scope's offset only as far as that volts/div allows (SDS2104X Plus: +-2 V up to 100 mV/div,
    +-20 V up to 1 V/div). Read DC levels in two looks, coarse then offset, and stop zooming at a floor.
- **Write the first real use of the thing as a page of commands, before the boards are ordered, and look for the command behind every sentence that says "the firmware does".** Gates and tests see what
  somebody wrote; they pass over what nobody did. A drone radar had 37 gates, planted faults in every checker and a simulated flight, and its page "from the bench to the first image" still found three
  things that the documents gave as done: the call sign in Morse that the licence asks for (and the logic could not have keyed one: it let the amplifier on only inside a sweep, which two bring-up steps
  also needed otherwise); the thermometer, power detector and memory on the board, read by nobody, beside an amplifier that runs 22 C under its limit; and the step from the GNSS program's answer to the
  track. Search the plan for "the firmware", "the controller", "the host", and put the function's name behind each. (DroneSAR, 2026-12-29; an hour and a half for all three, and the first ran on a real FPGA the same
  morning)
- **Two clocks that name the same second differently are held against each other by the data, not by a header.** GPS time runs 18 s ahead of UTC (since 2017); RTKLIB writes the first by default, NMEA
  sentences and most recordings the second. At 5 m/s that is 90 m, and every later step ran without a complaint. The converter now lays the precise positions on the receiver's own rough ones, second by
  second, and stops with the shift that would fit. (DroneSAR, 2026-12-29, tried with files under the wrong header)
- **Build the pretend board from the circuit's own model, not from the program that will talk to it.** Addresses, dividers, shunts and which expander bit does what come from the netlist, so a
  wrong constant in the program shows as a wrong reading. Then give the pretend board 16 faults, one at a time (a dead rail, a jack without its termination, a clock 100 ppm off), and require
  each to be named by the bring-up program, and the good board to pass. (ECP5-white-rabbit, 2026-12-24)
  **The formulas too, not only the constants:** the program and the pretend board had the same line for an input's threshold, and both left out the hysteresis resistor, which loads the divider: 0.6 of the
  DAC's voltage where the circuit gives 0.495. The bring-up would have called six good inputs bad, and every test passed. The pretend board now solves the resistor network node by node from the
  netlist's values, and the program keeps its formula. Any sum that stands in both is not tested. (ECP5-white-rabbit, 2026-12-26, found in review)
  **And the time constants.** A program moved a comparator's threshold and read the comparator 0.2 ms later; the pin's filter, 1 kohm and 1 uF, takes 1 ms, so a good board would have stopped at its
  first comparator. Forty-two tests passed: the pretend board had no filter there, and to save time it gave its slow parts fifty times the time that had gone by, waits of 0.2 ms included. Take every
  RC on a pin that a program sets from the netlist, and let a wait shorter than the slowest of them pass at its true length. Then give each part the error its data sheet allows (offsets, a common
  level) before writing the calibration that is to remove it: on a perfect pretend board a calibration cannot fail. (CostasLink-FMC, 2026-12-28)
