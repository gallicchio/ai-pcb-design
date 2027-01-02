# Supply inputs, joined supplies and mains

What stands between a plug and the first rail: fuses, reverse polarity, surges, inrush, two supplies that are joined, and mains.

## Input protection and mains

- **A fuse** (or PTC, or eFuse) on every input that can deliver more current than the
  board's copper and connectors survive. **Rate everything in series with it for the
  fuse's hold current, not the board's draw:** ECP5 build 31 put a 1 A / 0.5 W Schottky
  ahead of a 2 A-hold PTC, so a 1-2 A fault would have cooked the diode without
  tripping the fuse (both round-2 reviews). A 3 A SS34 in SMA replaced it.
  **An electronic fuse protects only what stands behind it.** On a battery input the surge diode (SMBJ28CA) and a ceramic capacitor stood ahead of the
  eFuse, and both usually fail as a short: the battery then feeds the short through the plug with nothing to stop it. A fuse that melts goes ahead of
  them, on the board or in the lead, and the page and the print beside the plug say so. (a private radio project, 2026-12-31; found in review)
  Three checks for the fuse that melts: it carries the board's current at no more than 75 % of its rating; it lies above the electronic fuse's limit;
  and the surge that the diode takes has a small part of its melting energy (0.14 of 1.65 A²s for a 3 A part). (a private radio project, 2026-12-31;
  from the data sheets)
- **Two supplies, two blocking elements.** A Schottky on the bench input keeps USB off
  the bench header; it does not keep the bench supply off USB's VBUS, which then
  back-feeds the laptop (ECP5 build 31; CopilotSDK round 2). Block each path: a P-FET
  on the USB path with its body diode pointing VBUS -> rail, gate pulled to ground
  (on) and lifted by the other supply's presence (off), as the Raspberry Pi Pico and
  Arduino do. It costs no drop on the main path; a second Schottky costs 0.35 V.
- **Trace a two-supply ORing in BOTH directions, with each FET's gate written out.**  A P-FET
  ideal diode with its gate grounded conducts both ways once the output rail is up: powered from
  the second input, it fed the rail back onto the first input's connector, which lifted the
  second FET's gate and turned it off, leaving the board on a body diode at 4.1 V.  The fix is
  one small N-FET (the first input's presence pulls the first FET's gate down; otherwise the
  second rail holds it up).  "Neither feeds the other" is a claim to derive, not to write.
  - An LM66100 that is "held off" by its CE still conducts from IN to OUT through its body diode: a 5 V antenna bias on the second input reached an antenna jack
    marked 3 V, in a circuit described as "held off otherwise". (DroneChirp-TXR, 2026-12-24, from the data sheet)
- **Put the fuse ahead of everything a student can reach.**  A PTC in the motor lead left
  the DRIVE probe loop, the driver's feedback and DRIVE OUT ahead of it, so a scope's ground
  clip on the DRIVE loop was a short that only the transistors limited (2.3 A, 28 W in one).
  Put it straight after the output stage's emitter resistors and take the feedback from
  behind it: the loop then corrects the PTC's 0.2-1.7 Ω, the motor gets exactly what the
  loop asks for, and the only unfused copper is the short run from the emitter resistors to
  the fuse, with no loop and no name.  The clamps and the snubber can stay at the
  transistors, ahead of it.  Ask of every probe loop: what does a ground clip here do?
  (Review round 1; Jason: "move the fuse".)  `check_circuit` asserts the set of parts ahead
  of the fuse, and that none is a TP or a connector. (PID motor board, 2026-10-24/26)
- **A PTC opens only above its trip current, and its own resistance is in the circuit.**
  Between hold and trip the data sheet promises nothing; the PID board's full-drive stall
  (0.61 A) sits between the 0.35 A part's 0.35 and 0.70 A, so "it opens a stall in seconds"
  was false (minutes, or never), and a smaller part does not cure it: the 0.30 A part's
  own 3 ohm pulls the stall current back below its 0.60 A trip.  Simulate the fault with
  the fuse's resistance range in the deck, read the typical time-current curve, and if a
  short can put a rail across the open fuse, take the higher voltage grade. (PID motor board, 2026-10-24/26)
- **Split rails with series reverse-supply diodes want a clamp from each rail to ground.**
  With one rail connected and the other open, the loads drag the open rail past ground and
  reverse-bias its electrolytic; a Schottky from each rail to ground, reverse-biased in use,
  holds it within 0.4 V.  The same part as the series diodes costs no order code. (PID motor board, 2026-10-24/26)
  - **Simulate the missing rail before adding them.**  The op-amp board (ceramic bypass only)
    with one rail open, a follower, IN+ over +/-12 V: the open rail floated from -1.7 to
    +8.7 V (or -12.7 to 0), each rail LED saw at most 5.2 V reversed through its 10 k, the
    other supply gave at most 14 mA.  With nothing polarised there was nothing for a clamp to
    save.  The one stress was an input driven far below a missing -15 V: 6.9 V of B-E reverse
    bias on the input pair, past the 2N3904's 6 V, which a rail clamp does not prevent (the
    input is outside the rail, not the rail outside ground).  The fix there is a line in the
    handbook: turn both rails on together.
- **A series diode's resistance at a few milliamps couples load current into anything
  referenced to that rail.**  On the PID board the motor's current through the -15 V
  diode (several ohms at 4 mA) moves the fader track's midpoint, which asks for more drive:
  with TARGET from a ground-referenced jack the loop rests at a volt of DRIVE, stuck in the
  friction.  A source referenced to the same rails (the knob) cancels it exactly. (PID motor board, 2026-10-24/26)
- **Hot-plugging a supply on a cable rings.** The cable's inductance and an all-ceramic
  input make an LC that rings to about twice the supply at contact (Linear Technology
  AN88): 12 V becomes 24 V or more. Damp it with a bulk electrolytic or polymer capacitor
  (its ESR is the damping), and clamp with a TVS above the working voltage.
  - **5 V from USB does it too, and small regulators are the part that minds.** Three TPS7A20 (6.5 V absolute maximum) on a
    bare VBUS saw 7.0 V at plug-in in SPICE. 0.47 ohm in series and 1 uF at the socket brought it to 5.0 V, for 0.13 V at
    full load. (BenchRF, 2026-12-23, simulated)
  - A bead in place of the resistor is no cure: it saturates. 600 ohm at 100 MHz (0.2 ohm at DC) and 4.7 uF: 5.3 to 6.9 V over cables and corners, on a part that bears 6.5. 10 uF: 6.2, and past USB's 10 uF for a device with the 0.1 beside it. 0.47 ohm in the bead's place: 5.7. (BenchPower, 2026-12-26, estimate)
- **A regulator with a large output capacitor needs a way out when its input is shorted.** With VBUS shorted in SPICE the
  outputs stood 2.2 V above the inputs and up to 12 A flowed back. One Schottky diode before all the regulators cut the
  difference to 0.01 V. Simulate the collapse, not only the unplugging, which was harmless. (BenchRF, 2026-12-23, simulated)
- **Protect the input:**
  - reverse polarity: a P-MOSFET with its gate pulled to ground through a resistor and
    clamped by a zener, or an ideal-diode controller (a series Schottky wastes
    0.4 V × I);
  - overcurrent: a fuse or PTC that opens below what the copper and the connector
    survive, or an eFuse, which also limits inrush;
  - a TVS. A 12 V, 5 A brick can make a dropped paper clip across two pads hot enough
    to burn a finger.
  - **That P-MOSFET protects nothing while a second source holds the rail behind it up.** USB fed a 6 V rail through its own switch; the current came back through the buck's coil and the body diode of its high-side transistor,
    the input rail stood at 4 V, and a gate tied to ground turned the P-MOSFET on: 4 V on the open input connector, and a reversed supply would have been let in, limited only by the transistor's threshold, under the fuse's rating.
    The cure in its next revision, simulated at 10 to 60 V: two P-MOSFETs source to source, both gates resting on the sources through 100 kohm, turned on by one NPN whose base asks for 7 V **at the common source**, which the second transistor keeps clear of the
    rail behind. (A zener in series with the gate resistor, the first idea, left too little gate voltage at 10 V.) The same pair limits the inrush, 19 to 123 A before and 0.6 to 1.5 A after, if the slope capacitor runs from the output to the NPN's **emitter** (100 nF, 10 kohm to
    ground): straight to the gates it turns them on at the moment of plugging in. Simulate also the plug pulled for 1 to 100 ms: the gates are then still on. Earlier reviews had read the circuit; writing "blocks when it is reversed" beside it and asking "always?" found it. (a private radar receiver board, 2026-12-29)
  - **Ask the reverse-polarity transistor for its pulse rating: a battery pushed on to the plug fills the input capacitors through its body diode before the gate has any say.** 100 uF behind a 6S pack drew 70 to 145 A for some
    20 us in likely cases, 288 A in the worst corner, through a part rated for 60 A in pulses; two reviews had looked at its steady current only. Simulate pack, lead (0.15 to 1 uH, 10 to 30 mohm), fuse and capacitor (its
    series resistance decides), and hold against it the diode's pulse limit, the fuse's I2t and the voltage behind. A 200 A part in the same package cost $0.65 more. (DroneSAR-D, `sim/plug_in.py`, 2026-12-26; simulated)
- **An input switch that slows the inrush works its MOSFET in the linear region: check the switch-on current against
  the safe-operating-area diagram's DC line, at the highest input voltage.** (BenchPower, 2026-12-23) A gate
  capacitor sets it: I = C_bus x I_gate / C_gate. With 2.4 mF on a 12 V bus the first value, 22 nF, gave 5.9 A into a
  part that stands 1.1 A for 10 ms at 12 V, and 0.51 A for ever, though it is sold as a 1.4 mohm, 100 A part. 1 uF
  gives 0.13 A. Compute it with the bus at its largest and the gate current at its greatest, in the build.
  - **Clamp the gate to the source when that capacitor is large.** At power-off it holds the gate up while the source
    falls, past the 20 V the gate stands: a 12 V zener diode from gate to source, cathode at the gate.
  - **A bench supply's current limit for the first power-up must exceed the inrush,** or the bus never fills and a good
    board looks shorted.
  - **The same capacitor turns the switch on for an instant when a live plug goes in.** Check that case too: [the rule and its
    cure](fuses-and-limits.md#fail-safe-enables-and-cut-offs). (a private radio project, 2026-12-31)
- **Mains stays off the board:** a certified (UL/ETL-listed) external adapter. A board
  that touches mains needs the creepage and clearance of a safety standard (IEC
  62368-1), which no board here has had.
- **An isolation gap is measured in the finished box, not on the bare board.** A carrier board kept 5.0 mm between the supply cable's side and
  everything else on all four layers. In its box an earthed aluminium strap bends over the board's edge, 3.0 mm away from it, and the cable side's
  copper ends 0.6 mm inside that edge: 3.6 mm, in the drawing, to a strap that is bent by hand. That much air still holds the test voltage of 1500 V,
  so only margin was lost; but the page promised 5 mm, and no check knew the strap. Count every piece of metal that passes the board's edge, its
  screws and the wall, and the copper that ends near that edge, and give the check their places. (a private radio project, 2026-12-31; measured on the
  files in review)
  In the cured layout the cable side's copper ends 2.1 mm inside the edge on all four layers, which makes 5.1 mm to the strap. (a private radio
  project, 2026-12-31; measured on the board file by a second reader)
- **A shielded cable can join two earths that the board keeps apart: decide what happens to its shield, and write that beside the plug.** The jack of
  an isolated input had its shield on the board's ground, which is the box. Outdoor cable is often shielded and earthed at its far end: the isolation
  would have been bypassed, and the current between the two earths would have run through the shield and the jack. Prescribe an unshielded cable, or
  one whose shield is open at one end, or join the shield to ground through a high-voltage capacitor and a resistor. (a private radio project,
  2026-12-31; the net read in the netlist, the rest inferred, in review)
  **A warning and an instruction about the same thing stand side by side once.** The cure gave that shield a net of its own, 5.0 mm from the rest and
  joined to ground by a capacitor and a resistor. One section of the page then explained why a cable's shield must not join the two earths. Another
  section, the text for the box's label and a drawing told the reader to earth the shield at the box, and none of them said "leave it open at the far
  end". Copper was left under the shield's tabs as well: [the rule on metal shells](../mechanical/mechanical.md#connector-drawings-and-footprints).
  (a private radio project, 2026-12-31; found by a second reader)
  The page, the label and the drawing carry one sentence now: earthed at the one end, open at the other. The jack's shield is a side of its own, and
  inside the jack it may stand half a millimetre from the pins of the jack's own lamps, so read its drawing again after such a cure. (a private radio
  project, 2026-12-31; read, as drawn)
- **"Surge protected" needs a place: a diode chosen from a data sheet's indoor example is not enough for a cable that hangs outdoors.** A board fed by
  Power over Ethernet had one SMAJ58A, as in its controller's sheet. The same sheet calls that diode fit for "general indoor applications" and asks
  for additional protection against outdoor transients (TPS2373, page 33). It also stood 10.6 and 13.0 mm from the bridges, which lie ahead of it.
  Cures: an outdoor surge protector at the box, named in the parts list, or a larger diode and one part for each pair ahead of the bridges. (a private
  radio project, 2026-12-31; read, in review)
- **Budget the bench input from the supply's terminals to the rail, at full load.** ECP5-2ADC-2DAC's J601 is a 0.1"
  2-pin header, then an SS34 and a PTC: 5.00 V at the supply was 4.52 V at J601 through a BNC cable and thin wire,
  and 4.22 V on +5V, at 0.385 A with the FPGA unconfigured. Configured, it draws nearly twice that. Give a bench
  input a connector that takes real leads (a screw terminal, a barrel jack), an ideal-diode FET rather than a
  Schottky where the drop matters, and a rail window that the board's own drop fits inside. Tell the person at the
  bench to use short, thick leads straight to the input. (ECP5-2ADC-2DAC board A, 2026-11-16)
- **An eFuse with an output clamp is "not recommended" for joining two supplies**, by its own data sheet; the
  version with an overvoltage lockout is the one made for it. The sentence is in an application note near the end of the
  sheet. Search a data sheet's
  text for "not recommended", "must not" and "do not" before trusting a headline feature. (CostasLink-FMC, 2026-11-25)
- **Joining two supplies: use the eFuse maker's own figure, then read the footnotes around it.** Four things the
  figure did not show: the overvoltage lockout's thresholds are 9 % apart, so a lockout set just above the supply
  never releases; an unpowered part lets its open-drain "input good" pin sit as high as 1 V, which the other part
  reads as a command, so pull that line up from the supply it reports on and not from a logic rail; a reversed
  input is limited relative to the output bus, not to ground; and the current-monitor pin tolerates only 50 pF. (CostasLink-FMC, 2026-11-25)
  - **Work out where the lockout lets go, at the resistors' and the chip's worst corner, against the highest supply the label allows.** This board's
    lockout let go only below 13.3 to 14.3 V, with "11 to 15 V" on its label: a supply rings past the trip as it is plugged in, and 15 V then
    holds it out for good. One resistor moved the release to 15.2 to 16.3 V and the trip to 16.7 to 17.9 V. A gate computes it from the netlist now (`tools/jack_range.py`, 2026-12-24).
- **A supply selector is fast or slow by how one pin is tied: look up the mode that your wiring selects, then compute the dip.** The TPS2121 changes
  over in 5 us only while its CP2 pin is above the reference; with CP2 on ground it takes 100 us. The dip is time x current / the capacitance that is
  left at voltage: 100 us x 1.07 A / 42 uF = 2.5 V on a 5 V rail, enough to reset the processor, where the page said "without a dip". At 0.09 A it is
  0.2 V and harmless. (a private radio project, 2026-12-31; computed from the data sheet, in review)
  With CP2 on a divider at 1.55 V the same board dips by 0.15 V. **The first sum of that cure began at the wrong place:** "the supply leaves at 3.98
  V" was true ahead of the selector. Behind its 0.1 ohm, at 1.4 A, 0.14 V less were there, and the margin of 0.03 V was gone. Two more capacitors of
  22 uF gave it back. (a private radio project, 2026-12-31; computed, found by a second reader)
- **A protective clamp sets the highest input, not just the output.** A switch that clamps at 13.7 V must be fed
  under 13.3 V or it dissipates; if the bus above it may reach 15 V, take the unclamped version. (CostasLink-FMC, 2026-11-25)
- **Set a current limiter for faults, and measure the current for everything else.** A limit set at the standard's
  1 A would trip in normal use on a module that draws 0.9 A. Set it above the worst normal draw, report the
  measured current, and say in the documents that the module can exceed the standard's figure. (CostasLink-FMC, 2026-11-25)
- **Gate a part's supply and you must also gate whatever drives its inputs** (CostasLink-FMC rev B, 2026-12-01).
  The window comparators' 3.3 V was switched off with the carrier's VADJ, rightly (their LVDS outputs go into the
  FPGA's bank); the amplifiers driving their inputs through 22 ohm and the DACs holding their thresholds through
  100 ohm stayed on, about 18 mA each into input clamps rated for 10 mA. The power-state rules judged logic pins
  only, so a check that ran in eight states passed it. For every rail that can be off while another is on, list each
  analog source on the on side that reaches a pin on the off side, and the current its series resistance allows.
  - **A converter that is disabled counts as off, and its bus pins with it.** The TPS55288 rates SCL and SDA at its own
    VCC + 0.3 V, and VCC is made inside, only while it is enabled: four of them, off by default, could have held two
    I2C buses down. A 2N7002 in each line, gate on that converter's VCC, source at the converter, lets go of the bus by
    itself. (BenchPower, found by a reviewing agent from the netlist, 2026-12-23)
- **An interlock on a depletion-mode stage must wait for the gate, not only for the negative rail.** The drain switch opened as soon as -4 V
  was there, but the op amp that drives the gate had only just got its supply: 2.6 mJ in the stage, worst when the rail was
  still at -2.2 V from the last time. 1 uF on the switch's gate node (10 ms late) made it zero. Simulate switch-on from
  every state the negative rail can be left in, from the netlist, with the thresholds at both ends. (a private radar receiver board, 2026-12-23)
- **And at switch-off the gate's supplies must outlive the drain.** One enable took away the drain switch and the gate amplifier's rails together: they were gone in
  0.5 ms, the drain took 2 ms to empty, and the gate rose to 0 V in between. The author had simulated it, saw 0.1 mJ and passed it; a reviewing model held it against the
  maker's bias-down order, and a slower enable (a blank FPGA, only the pull-down at work) turned out to give 12 mJ. The cure is three parts at each regulator's enable, a Schottky
  diode from the common enable, 1 uF and 22 k, which hold it on for 8 to 25 ms while the drain switch opens at once. **Make the maker's sequence the pass or fail of the
  simulation, not the heat in a square-law model.** (a private radar receiver board, Kimi K3.1 Pro's review, 2026-12-23)
  Pulling the plug asks for the same, and small capacitors eat the margin: the gate's supply held for 28 ms against the drain's 21, but 24.8 against
  23.7 with capacitors at their least and a slow discharge. (a private radio project, 2026-12-30; simulated)
- **To lower a running supply's limit, tell the converter first and the monitor's trip after the current has come down.**
  The trip acts in a millisecond, the converter's loop in several: set together, a healthy load trips when its limit is
  lowered. A bench table run against the simulated board found it. (BenchPower, 2026-12-23)
- **On an RP2350A the four ADC pins (GPIO26 to 29) are not fault tolerant; the others are, for 5 V only while the chip has its 3.3 V.** A debug UART
  on 28 and 29 through 100 ohm gave a cable at 5 V a way into an unpowered board (IOVDD + 0.5 V is their limit, data sheet 14.8.2.1 and 14.9.1). Give
  sockets the other pins, or put 4.7 k in series. BenchPower's `gen/build_model.py` now knows which pins have a diode. (BenchPower, GPT-6.3 Astra's
  review, 2026-12-23)
  Without IOVDD the other pins bear 3.63 V and not 5.5 (table 1680). So moving a socket to them does not by itself cure a cable at 5 V on an unpowered
  board. (a private radio project, 2027-01-01; read in the data sheet)
- **Buffer a cable to a separately powered board with a hot-swap I2C buffer** (TCA4307) enabled by the far board's own
  3.3 V. Nothing back-feeds an unpowered device, and a stuck bus recovers. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **When two supplies are OR'ed and the stronger one can vanish, cap the load at what the weaker one can carry while
  both are attached.** Raising the heaters to 9 W on drone power would have put 3.4 A on a 3 A USB-C source for the
  limiter's first cycle, if the drone input dropped on the bench. With USB attached the cap is 7 W (3.0 A at worst);
  on the drone alone it is 9 W. Test the transition from the both-attached state, the one that actually happens. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Drop a supply for LEDs with a silicon diode, not a Schottky, when the drop is there to protect them.** WS2812B-2020 LEDs are rated to 5.3 V
  and a USB-C source may give 5.5 V. The worst case is with every LED dark, at microamps, where a Schottky drops next to nothing; an M7 still
  drops about 0.3 V (an estimate from the diode law; the sheet gives 1.1 V at 1 A). It also lowers the first LED's input threshold (0.55 VDD), which 3.3 V
  logic needs. The circuit model refused the Schottky once a supply behind a diode had a smallest drop as well as a largest. (BenchRF, 2026-12-23)
- **A second source on a buck's output can stop the buck from starting.** A converter with a bootstrap capacitor and a diode
  as its low side charges that capacitor only while its switch pin is low. USB through a Schottky held the 6 V rail, and
  through the inductor the switch pin, at 4.4 V: with USB plugged in first, or after an input dip, the main supply may never
  start. Take the second source off the rail with a P-FET that the input's own voltage turns off, below the converter's start
  threshold, and give the rail a bleed. (a private radar receiver board, 2026-12-23)

- **A USB device with its own supply must know whether the host's port is on.** With the board powered from its input and the
  PC off, an FT2232H still pulls D+ up to 3.3 V, into a dead port. How to tell it differs from chip to chip, so read that
  chip's own self-powered circuit: the FT232R's takes a divider from VBUS to RESET#; the FT2232H's takes VBUS to PWRSAV#
  (pin 59, 5 V tolerant) with the self-powered option set in its EEPROM. A divider on the FT2232H's RESET# also works, but
  that pin stands only VCCIO + 0.5 V, and VBUS is there milliseconds before VCCIO: add a Schottky diode from the pin to
  VCCIO. (a private radar receiver board; the first fix had the divider without the diode, and the second half of the same
  review caught it, 2026-12-23)
- **Work out what a P-FET on the USB path does at plug-in.** With its gate simply pulled to ground it put 66 uF on the port at
  once: 5.8 A in simulation. USB 2.0 allows 10 uF. 100 nF from gate to source, against the pull-down that is there, makes it
  0.54 A over about 3 ms. (a private radar receiver board, GPT-6.3 Astra's review, 2026-12-23)
- **A supply pin that draws milliamps should take the battery as it is; do not name it by a voltage the other board must
  make.** A radar head's interface had "12 V, 10.5 to 13 V" on one pin, for a 9 V regulator drawing 5 mA. The owner's supply
  is a 4S to 6S pack, 12.0 to 25.2 V: a linear regulator cannot make 12 V from 12 V, so the pin as written would have cost
  the other board a step-up converter beside a receiver. Made to take 10.5 to 26 V instead: 100 ohm in series, then the
  suppressor (26 V stand-off), then 50 V capacitors, then a regulator good to 35 V. The resistor goes before the suppressor so
  that it, not the suppressor, takes a ringing lead; it drops 0.5 V, filters the motor controllers' ripple with the
  capacitors, and is the fuse if the pack is reversed. Rate the capacitors at the full pack (1.9 x 26 V here), and
  remember what bias does to them: 4.7 uF at 50 V was chosen to leave the 2.2 uF the regulator asks at 25 V (an estimate).
  Ask "what does the user plug in?" before writing any supply's range. (DroneSAR-C, 2026-12-24; computed, nothing built)
