# Circuit and system simulation

ngspice, power and thermal models, Monte Carlo, and what makes a simulation believable.

## Simulate the circuit the copper makes

- **Before a maker's SPICE model is asked about stability, compare its open loop with the data sheet's curves where the question is.** TI's model of the THS4541 (SBOM932A, version 2.0) has
  one extra pole at 2.1 GHz: 0.6 dB and -110 degrees at 765 MHz. The same maker's data sheet draws 7 dB and -180 degrees there, a plateau that makes the part oscillate at low
  noise gain. By the model a circuit that oscillates by the curves has 84 degrees of margin. Read the library as text first: the poles are plain R and C. Where they
  disagree, work from the curves and look for the line on the bench. (DroneSAR-C, `sim/if_stability.py`, 2026-12-24)
- **Ask an amplifier's model for its data sheet's own closed-loop figures before using its bandwidth, its noise or its step.** For three months every simulation of a radio's
  baseband took a THS4541 for one pole at gain-bandwidth over noise gain, 320 MHz. The sheet has 500 MHz and 10 % of overshoot at that gain; a pole cannot overshoot, so no
  simulation could show that a step came back 0.6 of a grid square too far, past a threshold at 0.5. An integrator with a delay, fitted to the crossover and phase margin
  the sheet tabulates for three gains, gave the bandwidths within 16 % and the overshoot within 1 %. (CostasLink-FMC, `sim/baseband.py`, 2026-12-28; computed)
- **Take the capacitance of a slow-looking net from its laid length, about 0.1 pF a millimetre, and never by hand.** CostasLink rev A's received edge was measured at 11.5 to 15.8 ns
  where its model said 6.6, and stayed unexplained for two months. The model had 3 pF at a node behind 240 ohm; the board has 133 mm of track there, 15 pF, and 37 to
  151 mm more in front of it. With the copper in, the model gives 14.4 ns. The rule above is for paths where a millimetre matters; this one is for every net driven from
  100 ohm or more that has to be quick. (CostasLink-FMC, `sim/concept/edge.py`, 2026-12-28; the measurement rev A's, the cause computed, not yet confirmed on the bench)
- **Take each part out of an extracted model in turn: a part whose removal changes nothing is not in it.** A 3 dB pad on a routed board cost 1.4 dB in the model. Its two
  shunt resistors stood on the middle of a track, and the extraction joins copper at a track's ends only; nothing said that two nodes hung free. With the track ending at each
  pad the model gave 3.0 dB. A minute's loop over all parts shows it. (CostasLink-FMC, 2026-12-24)
- **Model an LM358-class output 2 V from each rail.**  TI: V+ - 2 V typical, V+ - 3 V
  guaranteed, and it sinks milliamps only about 2 V above V-; a model clamped at V+ - 1.5
  and V- + 0.1 overstated the drive by more than a volt. (PID motor board, 2026-10-24/26)

CostasLink rev A's receive chain had controlled-impedance lines everywhere:
- 0.29 mm CPWG;
- the 0.25 mm gap held along every millimetre;
- solid ground under all of it;
- a via fence.

It still lost about 30 dB at 5.8 GHz (bench, 2026-10-29). Two layout faults caused it:
- **the parts on the lines were not where the vendor's circuit puts them;**
- **the bias chokes fed a supply plane that both chains share.**

The checks the board passed could not see either fault, because none of them asks what circuit the copper makes:
- DRC and ERC;
- the net check and the detour check;
- the field-solved launches and the gerber parser;
- five design reviews.

A rough simulation of the as-laid circuit shows both faults in an afternoon. Jason: "Even if the simulation doesn't match exactly, it helps to know if it's going to roughly (and certainly qualitatively) work."

**Do it for every path that carries a frequency where a millimetre matters:** above about 500 MHz, or wherever λ/50 in the dielectric is under 2 mm. Do it before the order, then rerun it in the design review from the written board.

1. **Cut the paths at their ports.**
   - **What a port is:** every jack and every IC pin on the path.
   - **Representing an IC:** its vendor's S-parameters, or the datasheet's S11 and S22. For a part matched by external parts, use the admittance that the vendor's matching network assumes (CostasLink: Y = 1/50 − jωC_match).
   - **Scope:** the simulation does not need to go through the ICs, only between them: jack to pin, pin to pin, pin to jack.
2. **Extract from the written board, not the schematic.** Read the `.kicad_pcb` (CostasLink `bringup/layout/rfgeo.py`: tracks, arcs, vias, pads, zone fills).
   - **Each track segment of each RF net:** its width, length and layer.
   - **Each junction:** a branch is a stub. Record its length and what hangs on its end.
   - **Each pad:** a shunt capacitance to the plane under it, or the relief and what lies below that.
   - **Each via:** its inductance and the layers it spans. About 0.1 nH to a plane 0.2 mm down; about 1 nH through a 1.3 mm core.
   - **Each part:** between its own pads.
   - **Each part's ground return:** its pad, the track or pour to its via, and the via.
3. **Model every element.**
   - **Lines:** transmission lines, with Z0 and εeff from the stack's formula for each width and gap (`sim/rf_lines.py`).
   - **Parts:** the makers' Touchstone files where they exist (Murata, Coilcraft and the IC vendors publish them).
   - **Capacitors without a file:** C with its mounted ESL (0402: about 0.3 nH) and ESR.
   - **Inductors without a file:** L with its Q and its self-resonance, C_p = 1/((2π·f_SRF)²·L), taken from the datasheet's SRF. Above f_SRF the part is a capacitor.
   - **Ground returns:** series inductance. A 0.2 mm track over a 0.2 mm dielectric is about 0.3 nH/mm; a 0.4 mm track about 0.25 nH/mm.
4. **Simulate the reference beside it.** This is the vendor's circuit with the same parts placed at the pins: no lines and a via-in-pad ground. The difference between the two is what the layout costs.
   - **Anchor the model first where you can.** The vendor's evaluation circuit should give the datasheet's gain within a few dB, as the launch study anchors on its cached point.
5. **Sweep what is uncertain:**
   - ESL 0.2-0.5 nH;
   - each ground return ×0.5 to ×2;
   - εr 4.2-4.7.

   If the result flips inside that range (for example, a resonance wanders into the band), change the layout. Do not tune the model.
6. **Pass criteria,** across the band and 20 % either side:
   - the as-laid path within 1 dB of the reference;
   - no dip or peak of 3 dB that the reference does not have;
   - each IC port's return loss what the vendor assumed.

   Write a table and a plot per path into the design notes, so a reviewer can rerun them.
7. **Run the same simulation on the power and ground paths.**
   - **Supply pins:** each RF IC's supply pin, through its tracks, inductor and capacitors to their ground vias. Compare the impedance the pin sees across the band with the reference circuit's.
   - **Bias tees:** model each choke from its maker's file, and look at what sits on its cold end. Above its SRF the choke is a capacitor of a few hundred ohms, so RF reaches the cold end.
   - **Ferrite beads:** each bead at its DC current, with the capacitors after it. Find the bead-capacitor resonance and its damping.
   - **Plane islands:** treat each island as a cavity. List its modes, f_mn = c/(2√εr)·√((m/a)² + (n/b)²) from its size. List which chokes, relief windows and vias tap it.
   - **Coupling between chains:** from all of the above, the coupling from each transmitter or amplifier output to each receiver input through the rails, in dB. Compare it with what the receiver must reject.
8. **Tools.**
   - **The circuit:** plain ABCD cascades in numpy (`bringup/layout/lna_input_model.py`, 80 lines), or scikit-rf with the Touchstone files. Qucs-S, or ngspice's transmission-line elements, for an AC sweep.
   - **3D discontinuities only** (launches, wide pads, a via transition): openEMS. Its results go into the circuit as S-parameter blocks.
   - **The geometry:** `bringup/layout/layout_survey.py` reads the board file for everything gates 26-32 measure.
- **The as-laid simulation's own lessons** (CostasLink rev A, `sim/aslaid/REPORT.md`):
  - **Count the pads' capacitance on a thin dielectric.** An 0402 pad 0.21 mm over its plane is about 0.08 pF by the parallel-plate estimate, and 0.102 pF by DroneChirp's field solve, which is the one to use ("Pad capacitance to the plane", `guide/rf/lines-launches-and-layout.md`). Eight DC blocks, the shunts and the tees on rev A's receive chain cost about 2 dB at 5.8 GHz and 8 dB at 5.0, through gain blocks with a poor match. Void the plane under RF passives' pads, or use 0201 parts and fewer series parts.
  - **Take a CPWG's width from a field solver, not a closed form.** Rev A's lines are 53.7 Ω by a 2D finite-difference solve, where the closed form gave 49.8. Its couplers' quarter wave came out at 5.97 GHz, not 5.8, because the even and odd modes' εeff (3.20 / 2.73) were never computed.
  - **Find where a vendor's S-parameters are referenced.** A gain block's table is often measured at its evaluation board's SMAs, launches and lines included. It is not the pins.
  - **Fit at most one parameter, and say which.** Rev A's model matched the bench after one fit (C102's ground return, 0.14 nH extracted, 0.59 nH fitted). A model with several free parasitics fits anything and predicts nothing.
- **A rough model early beats an exact one late.** (CostasLink rev A, 2026-10-29)
  - **Rev A's model:** 80 lines of ABCD matrices, with lossless lines and an idealised LNA.
  - **What it did:** gave the bench's trend and most of its size, and named the part to lift.
  - **How far to trust it:** the anchor (the vendor's circuit at the pins) and the parasitic sweep tell you.
  - **What it settles:** whether the design will work roughly, and certainly qualitatively, before money is spent.
- **Simulate the baseband as well as the RF.** The field solves and the cascade covered every 5.8 GHz net; nothing
  covered the nets the latency is made of. A board's simulation plan needs a row for each stage of its critical
  path, not for each kind of solver. (CostasLink-FMC, 2026-11-26)
- **Bound a supply-spur path before modelling it** (same day, S3). Give each stage whose sheet has no figure at the
  frequency 0 dB, and the beads none at all; if the answer still passes, the unknowns don't matter. From two 2.1 MHz
  bucks behind beads and LDOs, the comparators' inputs saw 1.7 uV at most even so, against a 1.22 mV threshold step.
  The one path that did not pass that bound was a charge pump with no LDO after it feeding a comparator's VEE
  directly (2 mV p-p of its own ripple): look first for a switcher whose output reaches a sensitive pin without a
  regulator between. (CostasLink-FMC rev B, 2026-12-09)
- **A simulation fed a measurement by hand goes stale at the next route** (CostasLink-FMC, 2026-12-09, Prompt 71:
  "If something is out of date or if a simulation needs to be rerun..."). The synthesizers' loop-filter pickup
  simulation carried the couplings of a board routed 12 days and four routes earlier, typed in. The current route had
  put the SPI read-back line 5.8 mm beside the transmit charge pump at 0.30 mm: 2.2 degrees of LO phase at each edge,
  which the stale table could not show. Have the measuring tool write a file, the simulation read it, and the release
  run make both and gate the result. Then keep the nets apart in the router (a halo between the loop-filter nodes
  and every net with edges), not only in the check.
- **Solve the coupling you would otherwise assume** (same day). "A tenth of the line's own capacitance" per mm, scaled
  by a power of the gap, was half the field solve at 0.1 mm and five times it at 0.5 mm between two planes, where
  coupling falls off exponentially (0.030 pF/mm at 0.1 mm, 0.00003 at 1.0 on In2; the outer layers fall more slowly).
  A 2D quasi-static solve of the stack takes a minute for a table of gaps; keep the table in the simulation. (CostasLink-FMC, 2026-12-09)
- **Rerun every simulation after a route, diff its output, and read what each one reads** (same day). Of twelve
  rerun, one had changed: the carrier loop's, which runs through the chains as laid. A results file that changes
  points at exactly the numbers to look for in the documents. But the pickup simulation's came out identical, because
  its couplings were typed in (above): identical output proves nothing about a simulation that never looks at the
  board. List each one's inputs and ask which of them a route can move. (CostasLink-FMC, 2026-12-09)
- **Search the simulations for a board's name** (same day, after the route). Two more simulations carried numbers
  measured on an older board, each with a comment naming the commit: the reference clocks' lines, layer by layer
  (two routes old; one line now had 8 mm on another layer and a via more), and the copper share per layer in the
  thermal model. Grep every simulation for a commit hash, a build's name, "as laid" or "measured on". Then make it
  read the board (a walk through the net's copper from pad to pad is a few dozen lines) and run it in the release, or
  measure again and say where. (CostasLink-FMC, 2026-12-10)
- **Model vias as the gerbers make them.** KiCad's remove-unused-layers leaves a signal via with pads only on its
  outer layers and the layers it connects. A 3D model that drew a pad on every layer added about 0.36 pF and failed a
  via that is fine. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Footprints repeat pad numbers;** a pad table keyed by (ref, number) silently drops them. On one board that lost
  590 pads: the LTCC filters' ground pads, exposed-pad sub-pads, an SMA's ground posts. That's harmless for
  connectivity, but wrong for any EM or thermal geometry built from it. Keep every pad, and assert the count against
  the board. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## ngspice through the netlist

- **Simulate the exported netlist, not a hand-typed deck.**  `sim/pid_sim.py` parses
  `out/<stem>.net`, emits an R/C/D/Q/X line per component with behavioural models, adds the
  plant, and sweeps the switches and trimmers by name; a wiring mistake on the sheet then
  shows up as a wrong step response rather than staying hidden in a deck that says what was
  meant. (PID motor board)
- **Take a transistor's dissipation from its own pins.**  The stall sweep computed Q1's
  power as I x (V(+15 V) - V(DRIVE)) with DRIVE at the emitter resistors' junction, which
  quietly counted the 1 Ω resistor's I²R as transistor heat (3.7 W, of which 0.25 W was the
  resistor); when the fuse moved, DRIVE became a node past the PTC too.  Use V(collector) -
  V(emitter) from the netlist's own pins (`Deck.pin("Q1", 2)`), and say what a rounded-up
  figure covers when a check keeps it. (PID motor board)
- **Report a step's peak, its swing back and where it comes to rest separately.**  With
  sticking friction a step can stop past the target without ever overshooting; one
  "overshoot" number (peak past target) called the dead band an overshoot and "settles in
  1500 ms" meant "never enters the band round the target". (PID motor board)
- **Make the netlist-to-SPICE step refuse a value it has no model for.**  The sim stage ran
  before the schematic stage on the previous netlist; after the transistors were renamed,
  the old value fell through to the SOT-23 branch and every result was garbage with no
  error.  An unknown value stops the build with "rebuild the schematic first". (PID motor board)
- **`limit(x, lo, hi)` in ngspice is a random (Monte-Carlo) function**, not a clamp: an
  op-amp model written with it returned zero.  Use `min(max(x, lo), hi)`. (PID motor board)
- **"+15V" and "-15V" sanitise to the same node name** unless the sign is spelled ("P15V",
  "M15V"); the op point failed silently until it was. (PID motor board)
- **An integrator starts railed** unless the deck says `.ic V(<its output>)=0`; the
  scenario that switches I in needs it. (PID motor board)
- **Friction that lets the slider creep is wrong.**  Coulomb friction as `F tanh(v / v0)`
  with v0 a fair fraction of the working speed lets anything below break-loose creep, and
  a P-only loop then walks its residual away.  Make v0 tiny (10 µm/s) and add a Stribeck
  rise, `(Fc + (Fs - Fc) exp(-(v / vs)^2)) tanh(v / v0)`: the deck then sticks, slips and
  hunts on a slow triangle as the bench fader does, and ngspice (gear, 20-50 µs steps)
  still runs it.  `vs` is a fit to what the bench shows, so say so. (PID motor board)
- **Measure the natural frequency from the ringing, not from all the crossings.**  With
  friction, a step at high gain rings a few cycles (31 Hz) and then hunts slowly (5 Hz); the
  mean of every zero crossing in the first second gave 5 Hz and a D rule off the end of the
  trimmer.  Count crossings in the first 150 ms after the first half-cycle.  Settle to 5 %,
  not 2 %: sticking friction leaves a few per cent of dead band. (PID motor board)
- **Score a refit on the worst Monte Carlo board, not the mean.** A least-squares fit over a 12-board ensemble
  improved the nominal filter response but pushed the worst of 300 boards below its stop-band ask (39.7 -> 36.9 dB).
  A greedy search that scored each candidate value change on the worst of 300 boards met the ask with two parts. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Re-derive pad parasitics from EM** before trusting an as-laid fit. Pads were 1.36-1.47x the assumed capacitance,
  enough to push one row under its ask and pull another's pass band down 1.9 dB on the worst board. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## Model the bench and every setting

- **Put the bench in the setting the firmware uses, and tune no constant on another.** A test bench ran an ADC in its
  16-clock test-pattern mode; the firmware runs it in the 10-clock one. A capture tap tuned on the bench (13) answered
  every X-band pulse in the S band on the board simulated whole; the right one is 10. Any constant tuned on a block's
  bench is checked again on the whole board with the real firmware. (a private radar receiver board, 2026-12-23)
- **A bench that reads a clocked model at the very clock edge races it.** Logging a DAC's outputs at the edge that changes
  them mixed old and new words: "every second sample lost" and "117 MHz off", twice, in a design that was right. Read
  `#1` later. Suspect the bench before the design when a fault is exactly half a sample rate. (a private radar receiver board, 2026-12-23)
- **Simulate a feedback loop with its sensor's noise and quantisation before trusting
  its gains.** The Halloween board's levitation loop held the bat at the first tuning,
  but with 0.6 A rms of chatter (1.4 W) from Hall-sensor noise through the derivative
  term. Averaging the ADC and a lower bandwidth took it to 20 mA rms (1 mW) with the
  same catch range (`OWLternatingCurrent/sim/physics/levitation_loop.py`).
- **Put the bench on the model before quoting a number in a handbook.** (op-amp board bring-up plan, 2026-11-15)
  - The simulated bench's board is the SPICE deck that designed the board, plus what a student hangs on it: a metre of
    coax (100 pF) and a scope's 1 Mohm and 15 pF on the output, 50 ohm behind the generator, a meter's 10 Mohm, a x10
    probe's 12 pF.
  - Run against that, three sentences of the handbook turned out to be true of the bare board only: "clean edges, no
    ringing" is 9 % of overshoot through the cable the same sentence tells the student to use; "2.2 nF leaves it
    clean" is 30 % and two and a half cycles; "the gain is 10.1" is 9.7 to 10.6 with amplitude.
  - **The check behind a sentence must measure what the sentence says.** The design's cable check measured the ripple
    left 30 us after the edge (none: it does not oscillate) and the handbook wrote "clean". Overshoot and cycles of
    ringing are the words a student would use, so they are what to compute.
- **Enumerate every switch setting in the model; it takes a tenth of a second.** Three two-way DIP switches are 64
  settings. The operating point of each found the one that breaks the handbook's "a rail over 10 mA is a fault" (no tail
  with both feedback sliders on: 14.5 mA, nothing wrong), and gave the power-up ramp its current allowance at each
  voltage for any setting the board may arrive in. (op-amp board bring-up plan, 2026-11-15)
- **Every Monte Carlo varies the board as well as the parts** (Jason, 2026-11-22: "include variation in the PCB
  materials and fabrication process as well as components"). (DroneChirp-TXR, 2026-11-22)
  - **What to vary:**
    - each dielectric's thickness, εr and loss tangent;
    - copper thickness and roughness;
    - the etch (trace width, CPWG gap, printed-stub length and width), correlated, since over-etch narrows a trace as
      it widens its gap;
    - solder-mask thickness and εr;
    - via drill and plating;
    - layer registration;
    - placement offset on 0402 pads.
  - **Correlation:** draw board-wide parameters once per board and panel-wide ones once per panel. Never draw them
    per part.
  - **Report:** each band's spread broken down by source (parts, laminate, etch, mask, registration). The breakdown is
    the evidence for or against paying for impedance control.
- **Play recorded signals through the model, not only made ones.** Two different pulse receivers each passed thousands
  of made pulses and then failed on recorded ones from a real source: a real pulse had a skirt 80 ns ahead of it and a
  tail of 200 ns, both 25-35 dB down, which a strong signal lifts over a fixed threshold. One board needed a diode and an
  RC in its schematic because of it, which made pulses would not have shown before the order. Also cut the middle out of
  a long recording to get a short pulse with real edges. (a private radar receiver board, simulated, 2026-12-23)
- **Give a simulated event a random phase against every clock, and use causal filters.** With every pulse at the same
  point of the ADC's clock a setting passed that failed 11 of 720 once the start was random. A zero-phase (FFT mask)
  filter shows a strong pulse before it arrives, and sent the search for the best timing the wrong way. Start each
  filter and hold capacitor at its resting value, not at 0: a level that began at 0 V looked like an enormous pulse. (a private radar receiver board, simulated, 2026-12-23)
  - **A rule about timing needs its worst moment brought about on purpose.** "Nothing moves on the sensor's wires during a sweep" had a planted fault that was found every time, until the sensor was started 3 ms sooner and the
    same fault passed: ten readings had happened to include one in the 27 us that matter. The model now has a mode in which its data come 14 us before each sweep, measured on the pause before, and the test
    fails if that did not happen at least twice. (DroneSAR, `ism330_model.v`, 2026-12-29)

- **Give each simulated chip the faults its data sheet allows, or the bring-up program is written for a chip that nobody sells.** The simulated I/Q modulator of a 5.8 GHz
  card had no carrier leak. The self-test judged its first message before it trimmed the leak, and passed on the simulated board every time. The part's sheet gives a leak
  of about -21 dBm there, as large as the whole distance to the next decision threshold: every good board would have failed at its first point. Go down the sheet's table and put each
  typical offset, leak, gain error and drift into the model before the program's order of steps is fixed; then the order (trim first, judge after) comes out by itself.
  (CostasLink-FMC, `gateware/bringup/tb/test_board.py`, test `leak`, 2026-12-29; simulated)
- **Add up everything that takes from a decision's margin, not the noise alone.** A link was given 32 dB because noise asked for it. The parts' fixed errors (carrier leak, quadrature, two amplifiers' gains, compression,
  overshoot) were each "small", and nobody had summed them against the half step between messages. Drawn from their data sheets for 100 boards, they left 0.43 of the 0.50 step on a
  grid of 3 x 3 and 0.29 on one of 5 x 5, and only with the leak trimmed again after 10 °C. (CostasLink-FMC, `sim/concept/points.py`, 2026-12-29; computed)
- **A delay budget ends at the antenna, not at the board's edge.** A sum from jack to jack was made leg by leg, and yet a station that transmits while it receives needs a filter in front of the receive jack against its own
  transmitter: 0.6 to 1.8 ns that no table held. List what must stand between the board and the world for the thing to work at all, with its delay, loss and noise. (CostasLink-FMC, `sim/concept/own_transmitter.py`,
  2026-12-29; computed)
- **Put your own lab's antennas into the link simulation, as measured.** Two grid dishes sold as 24 dBi gave 19 to 22, facing each other 16 m apart on a network analyzer, so the range was 1.1 to 1.9 km and not 2.0. They also
  added two things that no list had: copies of the signal 1 and 2 ns late, each about 18 dB down, and 1.6 ns of delay in each pass. Divide the cables out first: an early copy at -1 ns was the cables' own. The file of a
  measurement made for another purpose is often enough. (CostasLink-FMC, `sim/concept/measured_air.py`, 2026-12-29; antennas measured, messages simulated)
- **Limits that were found one at a time may all spend the same reserve: run every known fault together once.** Echo, noise, own transmitter, drift and bent grid had each been judged alone, against the same half step. Together
  the coarse grid still made no error in 43 200 messages, and the fine one some, which moved its settling time from 1.2 to 1.65 ns. (CostasLink-FMC, `sim/concept/everything.py`, 2026-12-29; simulated)
- **A sliding filter invents data beyond the end of its array.** scipy's `minimum_filter1d` mirrors the first samples unless told otherwise, so "the level that lasts 1 ns" was found over 0.5 ns at the start of every
  record, and what an echo leaves behind came out up to twice too large. Pass `mode="constant"`, and draw the waveform beside the number: the picture for a talk showed that the number could not be right.
  (CostasLink-FMC, `sim/concept/over_the_air.py`, 2026-12-29)

- **Simulate the load switched off, too.** A supply switch was sized with its amplifier drawing 156 mA all the way down. In
  use the amplifier's gate is already off, it draws nothing, and nothing emptied the drain: over 5 ms above 1 V, where the
  data sheet wants it at zero before the gate supply goes. A 470 ohm bleed takes 2 ms. (a private radar receiver board, GPT-6.3 Astra's review, 2026-12-23)
- **Judge a stimulus by what it was made into, and print the limit beside the error.** Recorded pulses cut from 680 ns to 50
  were looked up under 680, so the score had no right limit, and a README said "just inside". With the right limit, and two
  stronger levels, 62 to 87 % of them missed. State the range of levels with every such claim. (a private radar receiver board, GPT-6.3 Astra's review, 2026-12-23)
- **Build the model from the finished netlist, or compare the two before quoting a result.** One receiver's accuracy was claimed from a limiter with four
  inductors where the board has one, an ideal elliptic filter where it has five fitted parts, one gain for two bands whose gains differ by 4 dB, and an offset
  tracker set four times faster than the one built. Each had been right when the study was made. (a private radar receiver board, GPT-6.3 Astra's review, 2026-12-23)
- **Run down the single wild result in thousands.** One pulse in 3300 was answered 26 MHz off, all others within 0.5 MHz. It was no noise: a hole in the
  pulse's leading skirt was taken for its end, at one level and one gain. One added condition cured it, and nothing else moved. (a private radar receiver board, simulated, 2026-12-23)

- **Work out each converter's loop with what a user may hang on it, not only with its own capacitors.** With 10 nF in its compensation a TPS55288 had 62 degrees
  alone and 29 with 2200 uF at the jack; 47 nF brought that to 51. An adaptive-on-time buck leaned on the resistance of its two electrolytics: write on the
  schematic that no polymers go there (BenchPower `sim/spice/loops.py`, 2026-12-23, computed).
- **Short each outlet in SPICE with the copper that feeds its fuse.** An eFuse at the end of 165 mm of track (15 nH) with 1 uF at its input saw 32 to 46 V at 20 V when its
  output was shorted (28 V absolute); 22 uF beside it held 26 V. The output pin goes some volts under ground for microseconds, past the sheet's limit, in the maker's own
  circuit too: only repeated shorts on the bench can clear that (BenchPower `sim/spice/short.py`, 2026-12-23, computed).

- **Fit a switching node's model to a published waveform before believing its overshoot.** A converter's inner transistors have no speed or capacitance in
  the sheet, and guessed ones gave 23 to 28 V at a pin that bears 25. Oscilloscope pictures in the maker's forum (a like board, rise 15 ns, fall 26 ns, 4 V
  over) left five pairs of values. Decide on the worst of the fits, and have the bench look at the node (BenchPower `sim/spice/ring.py`, 2026-12-23, computed).
- **Look at the gates when a simulated change lowers an overshoot.** 1 ohm in both gates of a buck pair took the peak from 34 to 30 V, but only because the lower
  gate had risen to its threshold: the two conducted together. In the upper gate alone 1 ohm gives 33 V and 4.7 ohm 30 (the same file).

- **A simulated clock rounded to whole time units is a tuning quantiser: carry the remainder.** Half a period of 125 MHz kept as a whole number of
  femtoseconds moves in steps of 0.25 ppm, so two PLLs hunted between two steps. Over one period of the phase detector (262 us) a step is 65.5 ps, and that very
  number stood in the notes for a day as something the real loop did. Add what the rounding leaves over to the next half period. An odd step in a noiseless
  simulation is worth a division: the smallest unit of time, over the period, times how long the loop looks. (ECP5-white-rabbit `gateware/g2/two_nodes.cpp`, 2026-12-24)

- **A signal-to-noise ratio has a bandwidth: write it beside the number, and use that bandwidth wherever the number is used.** One study
  found that a decision needs 32.1 dB, counted over the noise in the link budget's 200 MHz, with the receiver's true 276 MHz already
  allowed for. Another took the 32.1 dB over the noise in 276 MHz, so the 1.4 dB went in twice and the weakest usable signal stood at -55
  dBm instead of -57. Every script passed, and a slide showed it. A reader who compared two pictures' footers found it.
  (CostasLink-FMC, 2026-12-28; computed)
- **A model's operating point is read from the firmware's constants, never copied beside them.** A thermal timing model took a delay chip's
  drift at "code about 20" (4.6 ps/C). The firmware scanned codes 480 to 543, where the same data-sheet table gives 8.3 to 11.5 ps/C, so the
  drift in the flip-flop's eye was 7.4 to 9.3 ps against a 7.0 ps limit, not the 4.8 ps the gate had passed. Two audits found it from
  different ends. The scan moved to codes 16 to 79, and the model takes the worst code of the range that the firmware's own file gives.
  (DroneChirp-ECP5, audit of 2026-12-28; computed)
- **An option that can only help must never score worse than its absence: plot both, to the ends of the range.** A
  receiver model's rule for discarding corrupted blocks compared each block's noise with the quiet level, so at a strong
  signal it discarded good blocks: with the rule on, the model stood 24 dB less interference (20 dB against 44 dB).
  Compared with the tracked signal level, both read 44 dB. (a private link study, 2026-12-30; simulated)

## The whole board, run by its real gateware and firmware

What each of these found was a fault of the board, the firmware or the bench that no block's own test had shown. (a private radar receiver board, 2026-12-23)

- **Generate the bench from KiCad's netlist:** every chip a model on its own pins, the FPGA by its balls, series resistors as wires,
  pull-ups as weak drives. A part with no model stops the run. The image that runs is the one that will be flashed.
- **Give every rail its regulator's own rise and its own voltage.** Rise from the soft-start or noise capacitor in the netlist
  (100 nF on one LDO is 13 ms, 19 at worst), voltage from the feedback resistors, then all of them 3 % low and 3 % high. Found:
  a monitor's limit that refused a healthy 3.15 V rail, and fixed waits that were too short.
- **Firmware polls a rail's monitor up to a time limit; it does not wait a fixed time.** Test off and on again too: a
  negative rail with 10 uF and no load took over a second to go away, and the second start began from there.
- **Run the corners of the converters' and memories' timing as whole-board runs,** and let the bench check setup and hold at the
  chip's pins. A phase that depends on the FPGA's own routing is measured on the board by reading the pads back, not calculated.
- **Work out a synthesizer's divider input at the tuning rail, not only inside the band: that is where an unlocked loop waits.** Until it is programmed the charge pump is off,
  and the loop amplifier's input current (60 nA into 4.7 nF: 13 V a second) takes the tuning voltage to one rail. An oscillator made for 5.5 to 6.1 GHz stood at 6.24 GHz there, where its
  buffer had 2.75 dB less gain. In band 0.7 of 100 boards drawn from the data sheets' limits were under the divider's -5 dBm; at the rail 13 were. A divider that misses edges
  reads "too slow" and pushes the voltage further up, so such a board locks only if it wakes at the lower rail. Moving the tap's resistor from 115 to 91 ohm centred the
  spread in the window: 2 of 100, for 0.27 dB elsewhere. The spread was 11 dB wide in a window of 10, so no typical figure would have shown it.
  (DroneSAR-C, `sim/tolerance.py`, 2026-12-28; computed, nothing measured)
- **A PLL's feedback goes through a real clock buffer in the model,** or the phase it reports is not the board's.
- **Block RAM and registers start at zero on the chip and undefined in a simulator.** Say which in the bench, and give every address and
  counter register its starting value in the Verilog: a false alarm there hides the true ones. A capture memory's write address without one
  read back undefined, the processor took the value as an address and stood still for ever, silently. A trace of the program counter every
  20 us found the line in one run. (a private radar receiver board, 2026-12-25)
- **A scenario that did not get its settings must fail, not run on the defaults.** The saved settings grew from 84 to 96 bytes, the bench still
  loaded 84, the checksum failed and the firmware rightly fell back. Four of six scenarios would have passed or failed for the wrong reason;
  the simulator's warning ("Too many words in the file") stood in a log nobody searched. Search the console for "defaults" and the log for
  the simulator's own warnings, and count each as a failure. (a private radar receiver board, 2026-12-25)
- **A model that watches for overspeed complains after several short periods, not one edge.** Reconfiguration cuts a clock anywhere.
- **Strip the bench's progress marks before searching the console:** one fell inside the word a test looked for.
- **A shortened wait shortens everything.** If the bench runs the firmware's delays five times faster, the rails must still be real: print
  the simulated time at each step and read it once against the data sheets.
- **Slowing one clock in the bench to save time breaks the models that watch it.** With the converters' clock at a hundredth of its speed a PLL model with a fixed limit lost lock, and the board
  "failed". Such a limit belongs in periods of the clock, with a floor in time.
- **A bench that stops or speeds up a block during start-up hides how that block recovers.** To save time a bench held the receiver's clock until the firmware
  said "ready". On the board the receiver runs through the converters' training, its offset tracker follows the constant test patterns, and it then hears nothing for 6 ms. Only a second start,
  without the shortcut, showed it. Run every start-up shortcut's scenario once more with the shortcut off, or start twice. The same run showed a time that lay after "now" taken from it unsigned: a job due in half an
  hour ran at once, at every restart. (a private radar receiver board, 2026-12-24)
- **Simulate the state the board will live in, and every special value of a setting, not only a handy one.** Of a radio's 35 link cases
  32 had the two clocks 10 to 40 ppm apart, and there an error turned with the carrier and averaged to nothing. The other three had one clock and passed at the one
  distance they tried. White Rabbit holds both clocks at one frequency, which is its normal state: the error stood still, and at other distances the result was wrong by up to 9 steps of 86 ps. For each offset, phase, length or
  rate that a bench fixes, run zero, equal and exactly periodic too, each from several starting phases (RabbitEars, 2026-12-30).
- **Drive the net, not a name for it.** The bench pressed a button by writing to an alias made for reading, so the button was never pressed and the test waited for ever. After every press check that the
  board saw it.
- **Take every power stage through every loss of supply:** button off, watchdog, blank FPGA, input lost and back, each with that stage on. Most runs had been made with it switched off to save time.

- **An I/Q path's image is set by the tolerance of its two filters, so run the Monte Carlo on the pair.** Two fifth-order filters of 2 and 5 % parts gave -35 dB
  at half the band and -22 at its edge, -8 for the worst of 300. Capacitors of 1 % and coils of 2 % on the same pads, a few cents, gave 10 dB. Then ask what the image does to the result, not whether it looks good. (a private radar receiver board, 2026-12-23)
- **Fly the physics model with the firmware's own C, through a model of the real sensor.** Compile the control law's file into
  the simulation, read its limits from the firmware's own header, and give it the sensor where it sits, with its noise, offset,
  gain error and delay. A law that worked from the magnet's true angle then has to work from what the chip reads: here up to
  8 degrees wrong in the middle and useless 10 mm off it. Sweep each error alone and count successes out of 27 starts, not
  one run. (EGGdy Currents, 2026-12-24, `sim/egg/egg_fw.py`)
- **Take a coil's sign from the solved field, never from a typed constant.** Moving the winding's terminals reversed a phase, and a
  simulation with the signs typed in went on turning the right way in a world that no longer existed. The same solved numbers
  now write the firmware's header. (EGGdy Currents, 2026-12-24, `gen/firmware_field.py`)
- **Start a contact simulation resting on the surface.** Bodies put down off the middle of a dish began 0.6 mm inside it, and the
  stiff contact threw them out: it looked like physics. Solve for the height at which it just touches. (EGGdy Currents, 2026-12-24)

## Power integrity and DC drop models

- **A PDN model that finds each pad's ground via by distance hides island ground pads** (DroneChirp-TXR RC3,
  2026-12-11). A 100 pF decoupler's GND pad sat inside a heater drain pour with no way to ground, so it was an
  island that decoupled nothing. The PDN tool took the nearest ground via by distance, not by connectivity, so it
  modelled the pad as 0.18 nH from ground on every board.
  - Gate ground connectivity on its own: KiCad's nets in pieces, GND included, must be 0.
  - Never let a PDN curve stand in for that gate.
- **Before trusting a DC model's drops, check that its copper islands match KiCad's for every rail net.** Four joint
  bugs made loads look unjoined (DroneChirp, 2026-11-26):
  - overlapping track ends;
  - tees at an end shared by two stubs;
  - a pad touched by a passing track, tested against its inscribed circle rather than its polygon;
  - a track's end cap lying over a second pad.

## Thermal models

- **Take a thermal model's copper from the routed board, not from fixed tables.** The ECP5's model gave the cold slot's
  bridges fixed copper fractions (lines and In1 only). The zone's GND pours had spilled onto the bridges on F and B
  (about 60 % on the centre bridge), and as routed the timing drift rose from 3.49 to 4.41 ps against a 4.6 ps gate.
  On the pod the fills covered 50-85 % of F, In2 and B on every bridge. As laid, its drift was 10.43 ps, 2.3 times
  the gate; its first release candidate had been accepted at 4.00 ps on the tables. (DroneChirp-TXR, 2026-11-22)
  - Put no-fill rule areas on F and B over every thermal bridge, keeping the tracks.
  - Keep crossing signals on the layers next to the plane that stays whole across the bridge.
  - Extract each bridge's per-layer copper fraction from the board before judging thermal.
- **Take every part that crosses a thermal model's insulated boundary from the placement, not from memory.** A heated zone's plate model had
  the four jacks at the board's end and not the two antenna jacks that stand inside the zone with their plugs in the wind. An audit with its
  own model, built from the placement file, found them: each an estimated 0.028 W/K at 10 m/s. With them the zone needed 9.9 W of the 9 W it
  has, and the timing drift went from 3.5 ps to 4.4-5.8 ps against a 4.6 ps limit. A foam sleeve on each plug cures it, with no copper.
  (DroneChirp-ECP5, audit of 2026-12-28; computed, the loss an estimate)
  - A check that would have caught it: list every footprint inside the zone's outline that reaches the cover's wall or the open air, and fail
    if the model has no loss for one.
  - The same audit found that the cover's side walls and the sun on a dark roof were in no case of the model. Write the list of what the model
    leaves out where its results are quoted.
- **Compute a heat plate at its drawn shape before a design leans on it.** A plate against a radar head's bare back, guessed at 0.30 W/K, gave its amplifier 128 C. Drawn (2 mm aluminium, a 1 mm pad, what the
  connector and the jacks leave free, one wing in the air) it is 0.13 W/K and 148 C, against a limit of 170, and a part at the top of its data sheet's current passes the limit again. Solve plate, pad and board as sheets on
  one grid (2 s). It also said what helps: air through the gap 10 degrees, fins 8, a bigger wing 1 or 2. (DroneSAR, 2026-12-24, `sim/plate.py`; computed, not measured)
- **Hold a thermal model to the maker's figure for the maker's own board before believing it for yours.** Model TI's evaluation board with the same code and compare
  its junction-to-air resistance with the data sheet's (29 against 30 K/W); two errors of the first version, heat fed into signal pads and
  a loss remembered instead of read, showed at once (BenchPower `sim/thermal.py`, 2026-12-23).
- **Take an amplifier's heat from its efficiency curve at the power it will send, and run the model for the stack as it flies.**
  A linear 1 W amplifier (QPA9501) was modelled at one estimated current. Its efficiency curve gives 0.35 A with nothing sent,
  0.50 A at 100 mW and 0.66 A at 250 mW: 1.75, 2.3 and 2.8 W of heat, so the plan's "back it off for the sake of heat" was
  wrong. The model had also blown air on both faces of a board that flies with another board 11 mm under it: 156 C became
  186 C with air on the top face only, against a limit of 170, and a part at the top of its current range did the same by
  itself. With the amplifier asleep the board still made 5 W and settled at 83 C in still air. Cases a model prints, each
  with the limit it must meet: every power setting, the maker's worst current, each face with and without air, the hot part
  off and all else on. (DroneSAR-C `sim/thermal.py`, review of 2026-12-24; a model, nothing built)

## Second-opinion SI/PI checker: kisi (not yet tried)

[kisi](https://github.com/riehlies/kisi) (GPL-3.0, by David Riehl, TU Darmstadt) reads a `.kicad_pcb` with its
`.kicad_pro` (KiCad 6-10) and checks:
- every track's impedance against a target taken from the net class name (`50Z`, `90Z_Diff`), with a 2D field solver;
- per net: loss, return loss, TDR, via models, crosstalk, pair skew and a linear eye against interface profiles (PCIe,
  USB, DDR, LVDS, Ethernet);
- power: the regulator chain, DC drop per rail and in the ground return, PDN impedance per IC with its decouplers
  ranked by loop inductance, and a board and junction temperature estimate. (noted 2026-12-01, not yet tried)

**How to run it:**

- **Command line,** with JSON out, for scripts and agents:
  `curl -fsSLO https://github.com/riehlies/kisi/releases/latest/download/kisi.mjs`, then
  `node kisi.mjs gaps board.kicad_pcb` (what the analyses lack) and `node kisi.mjs check board.kicad_pcb`.
- **The browser page,** which runs offline; nothing is uploaded.
- **A KiCad plugin.**
- **Claude Code skills:** `/plugin marketplace add riehlies/kisi` gives kisi-prepare and kisi-si-pi-review.

Missing data (regulators, loads, interface ends) goes in `<board>.kisi.json` or the `PI_REG` / `PI_LOAD` fields.

**Where it fits:** an independent cross-check of our own tools, the way Freerouting was a second opinion on our router.
- **Impedance and vias:** em_lib's xsec solves and the openEMS via models.
- **Pairs:** `pair_skew.py`.
- **Power:** dc.py's IR drop, the pdn and cavity checks, the thermal plate model.

It is a fast linear estimate, validated against CST, HFSS and openEMS but not against measurement, with no IBIS,
equalisation or jitter. So it flags disagreements to look into; it doesn't sign a board off. Our own gates stay the
release gates.

**First use:** a routed DroneChirp board (pod RC3 or the ECP5). Name the net classes in its convention, or map them,
and compare its impedance map and DC drops with ours. Related tools it lists: KiPI (PDN for KiCad) and padne (FEM DC
drop).

- **A tool to try as a second witness: kisi** (https://github.com/riehlies/kisi, GPL-3.0, noted 2026-12-01 at Jason's
  suggestion; not yet run on any of these boards). What it reads, what it estimates and how it is run are
  above under this heading (down to "First use"). This adds:
  - Where our own tools already measure something (rail resistances, pair geometry, the as-laid RF chains), its
    figures are an independent check of the tool. Where we have nothing (PDN impedance per chip, a thermal map,
    a crosstalk scan of every net), it is a first look.
  - Read its `docs/models.md` before trusting a number, and download it only with the person's agreement.
