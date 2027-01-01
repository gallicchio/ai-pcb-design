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
- **Prove the pad in the cable before you take a termination off.** An input without its 50 ohm sees twice the voltage, so the test procedure asked for 20 dB in the cable first, and believed the answer. With the pad forgotten, 5 V
  would have met a comparator on 2.5 V. Now the program looks through the cable with the termination still on, compares the level with and without the pad's loss, and stops with the pad's name. An Enter typed
  ahead, or a closed keyboard, no longer counts as an answer either. (CostasLink-FMC rev C, 2026-12-31; simulated)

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
  The same for "by the test program". Two boards' pages asked for an amplifier switched on without a signal and for a steady carrier, and no program
  could do either. A list "step, command, what it prints" shows such holes at once. The commands stand in a bench program of their own now, so that
  the program in use still cannot do it. (a private radio project, 2026-12-31; tested against a model of the board's heat, never run)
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
