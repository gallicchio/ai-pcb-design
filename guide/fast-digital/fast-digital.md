# Fast digital

## Edge rates, lines and impedance

- **Check every net's edge rate against the fast-net list** (same board, 2026-12-16). (DroneChirp-TXR RC3)
  - A 125 MHz LVCMOS reference monitor, 135-175 mm from its driver to the connector, was in no fast list. The router
    treated it as slow, and its driver had no series resistor.
  - Simulated, it rang far outside the receiver's absolute maximum at every corner, and a ringing edge would
    double-count in the carrier's frequency counter. A 47.5 Ω series resistor fixed it, chosen by a corner sweep.
  - **Slow shift-register lines need the resistor too:** the driver's edge counts, not the clock's rate. At 100 mm and 13 loads
    33 ohm let the clock step back 0.21 V near the threshold; 330 ohm did not, and it also limits what a controller pushes
    into a chip whose own 3.3 V is off or shorted (50 mA down to 7 mA a pin). (BenchRF, 2026-12-23, simulated)
  - List every clock and edge-timed net from the schematic, not from net names. Check each against the fast list, and
    for source termination, before layout.

Written for the fast boards to come, from the sources below, when nothing here had
been tested on one of Jason's boards. Rules that name a board and a date have since been
filed beside them (DroneChirp, 2026-11-26; DroneChirp-TXR RC3, 2026-12-16).
Sources: Howard Johnson, *High-Speed Digital Design*; Eric Bogatin, *Signal and Power
Integrity — Simplified*; Henry Ott, *Electromagnetic Compatibility Engineering*; the FPGA
vendors' PCB guides (AMD/Xilinx UG583, Lattice's ECP5 notes).

- **Edges, not clocks, set the bandwidth:** BW ≈ 0.35 / t_rise. A 10 MHz clock with 1 ns
  edges has content past 350 MHz. **Give every FPGA and MCU output the slowest slew rate
  and lowest drive strength that meet timing.**
- **Sweep the drive strength of every unterminated bus before ordering, with the routed copper.** A DAC's 28 data lines,
  24 to 47 mm without series resistors at 235 MS/s: at 8 mA up to 1.7 V beyond the rails (rated 0.3 V) and settled
  anywhere from 0.8 to 2.5 ns between a strong and a weak driver; at 4 mA 0.4 V and 1.8 to 2.3 ns. The gentler driver
  was better in *both*, and the change is one word in the pin file. With no IBIS file at hand, bound the driver by its
  data sheet (0.4 V at the rated current is its highest resistance; take 0.45 of that as the strong one). (a private radar receiver board, 2026-12-23)
- **A slow serial bus behind a fast level translator still needs a series resistor; the FPGA's gentle drive ends at the translator.** A 283 mm
  clock tree to nine chips, driven by an SN74AXC8T245 (0.5 to 2 ns edges) with nothing in series: solved as routed, the edge stepped back 1.2 V
  inside one DAC's thresholds, and its sheet states no hysteresis: it could count one clock twice, at any bus speed. 33 ohm left
  0.9 V, 330 ohm 0.12 V at the price of a 40 ns edge (5 MHz at most). A tree of stubs has no matched value: take the largest the clock rate allows.
  Clock lines first; a select or latch line that rings before its data matters changes nothing. (`sim/slow_lines.py` solves the net's own copper; computed; CostasLink-FMC, 2026-12-24)
  Nor does the FPGA's own slow setting replace the resistor. With its maker's IBIS figures the push on a neighbouring wire stayed at 1.1 to 1.5 V for
  every drive and slew setting (0.8 V allowed), and at 0.29 V for each with 330 ohm. "Slow" slowed the rising edge to a third and left the falling one
  at 1.4 ns. (Vivado 2022.1, zynq.ibs 2.8; a private radio project, 2026-12-30; computed)
- **A trace is a transmission line** once its one-way delay exceeds about a sixth of the
  rise time. FR4 delays are about 6 ps/mm for outer-layer microstrip and 7 ps/mm for
  stripline, so with 1 ns edges anything over about 25 mm is a line. A line gets a
  defined impedance and a termination: a series resistor at a point-to-point source
  (22-33 Ω, so that it plus the driver's own impedance equals Z0), parallel or Thevenin
  at the end of a multidrop bus, or on-die termination where the chip has it.
- **Impedance comes from the fab, not from a formula.** Use the stack-up's thicknesses
  and Dk and the fab's own calculator (JLCPCB's), and order impedance control. Targets:
  50 Ω single-ended; differential 90 Ω for USB, 100 Ω for Ethernet, LVDS, HDMI, MIPI and
  SATA, 85 Ω for PCIe (100 Ω tolerated).
  - **Settle width and gap together, before layout, and put both into the generator as one entry:** the pour's clearance beside a controlled line is half of its design. 0.32 mm on
    JLCPCB's 7628 stack-ups is 50.3 Ω with ground at 0.25 mm and 49.0 at 0.20; for 0.20 mm JLCPCB's engineers wanted 0.305 (12 mil). (RabbitEars, solved in 2D and JLCPCB's e-mail, 2026-12-25)
  - **Then enter the width and gap that are drawn into JLCPCB's own calculator, on the stack-up that is ordered, and take the width that it gives for the target.** Its engineers check the order with
    their own calculation and stop it to ask when the numbers differ, even by 1 Ω, whatever another solver says. The page answers only in a browser, so this step is the owner's or a
    browser session's. (RabbitEars, 2026-12-25; the step itself has not been tried on an order yet)
- **Wide pads** (AC-coupling capacitors, connector pads) drop the impedance: void the
  reference plane under them.
- **Simulate the risky nets:** IBIS models of the drivers, a 2D solver for the
  cross-section, and openEMS (on the owner's workstation: `~/.local/bin/em-env`) for vias, launches and
  transitions, as in SyzygyRadioDrivers' `SMABridgeTestAnalysis/FIELD_SOLVER.md`.
- **A termination node carries the signal; route it as part of the RF chain.** A CML input terminated in 50 ohm to a VT
  pin puts the input's signal on VT. On the ECP5's GNSS lane 1, VT's 9.6 mm escape on In2/In3 (5 vias, decoupled
  far away) was the strongest inner-layer source near the chain, and cost 20 dB of self-isolation against the other
  lane, whose VT stayed on F.Cu. (DroneChirp, 2026-11-26)
  - Keep VT (and any termination common) on the outer layer, decoupled at the pins.
  - When an isolation result is worse than expected, dump the field on the inner planes. It points at the source
    directly; moving suspect copper one trial at a time found only 0.4 dB.
- **Read every fast net on the routed board for what hangs on it.** (CostasLink-FMC, 2026-11-26)
  - *An amplifier's output*: read its data sheet's section on capacitive loads before wiring it to anything but a
    resistor. A fully differential amplifier drove five comparator inputs and 80 mm of copper directly, where its sheet
    says that "can lead to an unstable response" and draws series resistors with the feedback taken at the pin. Leave
    the places even where the sheet's curve says none is needed.
  - *A tap* (a monitoring ADC's divider, a fallback loop's resistor): its resistor stands at the fast net, never at the
    far end. The ADC's divider hung on the comparators' nets with the ADC 60 mm away, so those nets were 80 to 176 mm
    long.
  - *A tap's bandwidth*: work it out. 1 k over 604 ohm into the ADC's 4.7 pF was 29 MHz, on an ADC the plan called a
    sampling scope for a 4 ns edge and the loop's simulation sampled at the amplifier's own 283 MHz.
  - *A resistor network that sums or terminates* stands at the load, and what runs the board is the driver's own
    line at the driver's impedance. Sixteen summing resistors at the connector left the joined node, a 27 ohm source,
    running 64 to 104 mm into 280 ohm: 36 % of overshoot. At the modulator, with the legs 50 ohm wide: 10 %. A dozen
    lines of ABCD matrices (`sim/tx_line.py`) decided it; the host board's own trace is part of the line.
- **A clock buffer's minimum input edge rate is a requirement to check like a voltage.** The buffer's sheet asks
  1.5 V/ns. Each oscillator drove a 1 k/1 k divider at its own end and the divided clock crossed the board: 500 ohm
  of source into the line's and the pin's 9 pF, on top of an oscillator edge of up to 5 or 8 ns: 0.11 to 0.22 V/ns,
  on a high-impedance line among logic. An oscillator rated into 15 pF drives a buffer beside it and nothing else;
  the buffer drives the line (series resistor at the driver, the end resistor at the receiver, to the receiver's own
  bias when it is AC coupled). (CostasLink-FMC, 2026-11-27)
  - **Size an AC-coupled clock by its first edge after a rest, not by its steady swing.** The coupling capacitor
    holds the line's resting level, so the first step lands whole on one side of the bias: a 1.75 Vpp clock about a
    1.25 V bias is 0.4 to 2.1 V once running and 3.0 V on that edge, on a 2.5 V part. The swing that keeps the pin
    inside its absolute limits there (about 1.1 Vpp here) is the one to draw.
  - It was found only because that net would not route. The parts-at-their-pins gate measures a part against a chip
    pin on its net, and the divided clock's net had three passive pads and no chip pin. **List the nets with no chip
    pin and say what each is.**
- **One oscillator for two chips: add up both loads and the line, and hold the sum against the load on its sheet.** A 32 MHz clipped-sine oscillator
  promises 0.8 V into 10 k and 10 pF. It fed a radio chip through 220 ohm and 10 pF and, over 21 mm of line, an inverter for the processor's clock: 9
  to 19 pF in all. The effect is not known, so the plan has a measurement for it, with a low-capacitance probe on the first board; without that swing
  the processor has no clock. (a private radio project, 2026-12-31; computed, in review)
- **A node that several drivers join is a line, and its source impedance is theirs in parallel.** Four legs, each
  68.1 ohm with its 50 ohm line behind it, drive the joined node from 29.5 ohm. Laid as a 50 ohm track 24 to
  30 mm long it overshoots 14 to 20 % at the far end where the drive alone gives 10; at 35 ohm (0.30 mm between
  planes) it does not. Width is free there: use it. (CostasLink-FMC, 2026-11-27)
- **An assumed driver edge can invent a shortfall: get the maker's IBIS model before acting on an edge rate**
  (CostasLink-FMC rev B, S4, 2026-12-09). A clock buffer's input was judged at 0.9 V/ns against its sheet's 1.5 V/ns,
  with the 74LVC1G17 driver's edge assumed at 1.0 ns and 20 ohm. TI's IBIS model (on the part's product page, a
  SCEMxxx.zip; the -Q1 part has its own) gave 0.40 ns typical, 0.60 slow and 13 ohm, and the routed lines gave 1.5 V/ns
  typical. The model's [Ramp] (20 to 80 % into its R_load) and its pull-up and pull-down tables near the rails are
  enough for a linear source in a frequency-domain line model. Also judge an input against the sheet's row that
  matches how it is driven: a single-ended swing about a reference on the other pin is the differential-input row
  (0.75 V/ns there), not the full-swing LVCMOS row.

## Return paths, pairs and buses

- **The return current runs in the plane directly under the trace.** So:
  - never route a fast line across a split, slot or void in its reference plane, and keep
    it a few widths in from the plane's edge;
  - every layer change of a fast signal gets a ground via within about 1 mm (two for a
    differential pair, one each side);
  - where the reference changes between a ground and a power plane, put a stitching
    capacitor beside the via.
- **Differential pairs:** routed together at constant spacing, on one layer where
  possible. Match the two lines within a few picoseconds (about 0.1-0.15 mm) at multi-
  Gb/s, compensating near where the mismatch arises (at the bend), not at the far end.
  Serpentine gaps at least 3-4 trace widths, so the meander does not couple to itself.
- **Groups:** match delays (per layer, not just lengths) to the interface's timing
  budget: DDR data and mask to their strobe within the byte lane, address and command
  to the clock, a parallel ADC bus to its clock.
- **DDR3/DDR4:** fly-by topology for address, command, control and clock, with VTT
  termination at the far end; data point to point; byte lanes over a solid reference.
  Swap bits within a lane, and lanes within the bus, only where the controller allows
  it. The controller's guide is the rulebook.
- **Crosstalk:** long parallel runs at least 3 widths apart, centre to centre; keep
  aggressor-victim parallel lengths short; stripline for long buses (its far-end
  crosstalk is nearly zero).
  In a flat cable, resistors at the driving end do more than a ground wire. 14 wires at 1.27 mm, 150 mm long, edges of 1.5 ns, four lines rising together: a
  neighbour at rest is pushed by 1.18 V with three ground wires and by 1.26 V with two; with 330 ohm in series in each driving line, by 0.30 V in both cases.
  (a private radio project, 2026-12-30; coupled-line computation)
- **Fibre weave:** at 5-10 Gb/s and up, one line of a pair over glass and the other
  over resin skews the pair. Route at about 10° to the weave, or ask for spread glass
  (1067/1078/2116 rather than 7628 or 106).
- **A push-pull output cannot share a bus.**  The MT6701's DO drives whether or not its chip is selected; a 74LVC1G125
  enabled by its chip select lets it share MISO with an IMU.  Read "high impedance when deselected" in the datasheet
  before sharing any SPI output. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **Before parts share a serial bus, find out how each one latches.** A synthesizer here shifts only while its
  select is low and acts on the rising edge; a step attenuator shifts on every clock, whoever is addressed, and is
  transparent while its latch line is high. The attenuator's line must rest low and pulse high after its bits are in,
  so it is the decoder's output inverted. A decoder also needs a strobe, or its outputs pulse while the address
  changes. (CostasLink-FMC, 2026-11-25)

## Fast vias, stubs and branches

- **Vias at multi-Gb/s:** an unused via stub is a quarter-wave resonator at
  c / (4·L·√εr): about 26 GHz for a 1.4 mm stub in FR4, harmless below 10 Gb/s on a
  1.6 mm board, harmful on thick ones (12 GHz for 3 mm). Use layer pairs that use the
  whole barrel, back-drill, or use blind vias. Size anti-pads for impedance and remove
  unused inner pads.

**Signal vias at 3-6 GHz on a 6-layer board** (DroneChirp, openEMS, 2026-11-26)

Stack: 1.6 mm, 6 layers, JLCPCB's JLC06161H-7628 (F-In1 0.2104 mm). The vias are the boards' signal vias, with unused inner pads
removed and a ground via 0.85 mm away except where noted. Worst of S11/S22, 50 ohm, at 3.75 / 5 / 6 / 12 GHz (DroneChirp, 2026-11-26):

| via | 3.75 | 5 | 6 | 12 GHz |
|---|---|---|---|---|
| F to In2, as built (removed-pad clearances) | -20.1 | -17.5 | -15.8 | -9.4 |
| F to In2, antipads 0.6 mm (0.7 on In4) on the stub layers | -24.7 | -21.9 | -20.0 | -12.5 |
| F to In2, antipads 0.8 mm (0.9 on In4) | -27.8 | -24.8 | -22.7 | -13.9 |
| F to In2, as built, no ground via | -21.7 | -18.0 | -15.5 | -11.7 |
| F to B through, as built | -25.6 | -23.4 | -22.0 | -15.9 |
| B to In2, as built | -23.4 | -19.9 | -17.5 | -9.8 |
| B to In2, antipads 0.6 mm on In1/F | -27.9 | -23.9 | -21.2 | -12.8 |
| B to In2, antipads 0.8 mm | -29.8 | -25.6 | -22.7 | -14.1 |

Compact models (series L, then shunt C on the far side):
- as built: 0.26 nH / 0.29 pF;
- 0.6 mm antipads: 0.17 / 0.19;
- 0.8 mm antipads: 0.07 / 0.12;
- F to B: 0.36 nH / 0.10 pF.

- **The unused stub costs more than the barrel.** A via that leaves on an inner layer has a stub below it. Prefer F-to-B
  through vias for fast clocks; they pass as built. (DroneChirp, 2026-11-26)
- **Where a via must change to an inner layer, antipad every plane layer past its joined span:** 0.8 mm (0.9 mm on
  In4), shrinking to a floor of 0.6 mm (0.7 mm) only where the hole would cut a neighbouring track's reference. (DroneChirp, 2026-11-26)
  - Don't hole the layer inside the main transition (In1 between F and In2) without modelling it; it gave no clear
    gain.
  - Hole a layer inside the span only where the barrel carries a branch beyond the line layer.
- **Each fast via needs its own ground via** within 1.0 mm. Place it outside the antipad (0.95 mm), or KiCad won't join
  it to the fill (`guide/kicad/`). It is worth about 3 dB. (DroneChirp, 2026-11-26)
- **A branch on the via node costs more than any antipad recovers.** A 0.55 mm, 0.15 mm-wide track to an 0402 100 ohm
  pull-down added 0.2-0.3 pF. (DroneChirp, 2026-11-26)
  - Loss over the ideal pull-down at 5 GHz: 0.58 dB.
  - With the part's pad abutting the via ring (no track): 0.36 dB.
  - What remains is the 0402 itself. If that matters, put the part before the via.
- **Two specs:** at most -20 dB to 6 GHz, and -15 dB to 12 GHz. Nothing on this stack except a through via passes the
  second; it only matters for the 2nd harmonics. (DroneChirp, 2026-11-26)
- **Every pad hung off a fast line forms a branch, so model the branch tree at the line rate.** On both DroneChirp
  boards, a flip-flop output's choke, loopback tap and injection resistor were chained off the DC block's pad: a 5.5 mm
  open tree. It resonates as a quarter wave near 5.2 GHz, and the 5 Gb/s eye at the balun fell from 310 to 187 mV. (DroneChirp, 2026-11-26)
  - The fault was in the planned copper from the first release candidate, and every DRC and connectivity check passed
    it. A small branch-tree model (`sim/tap_branches.py`: field-solved lines, EM pad capacitance, the eye) found it in
    minutes.
  - The fix: each pad on the line or on its own short arm, and no chained pads.
  - **A block copied to a twin board carries its faults with it.** Check the source board the same day.
- **A through via that leaves on an inner layer leaves a stub below it.** On a 1.6 mm 6-layer board, an F-to-In2
  via's 0.88 mm stub down to B, 0.2 mm from the In3 plane, made the transition -17.5 dB at 5 GHz. Keep the fastest
  clocks on one outer layer with no layer change, or give the stub large antipads on the planes it passes, or drop
  its end pad. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Put the resistor of an option at the chip that drives it.** Two more outputs of a clock buffer could be joined to a jack by 0 ohm resistors beside the jack. Left unfitted, they ended 47 and 41 mm of track that the chip still
  drove at 10 MHz. At the source, an unfitted option leaves a few millimetres. (ECP5-white-rabbit, 2026-12-31, found in review)
- **Every fast signal via needs a ground via within about 1 mm,** and the inner ground fills need stitching at 3 mm
  or less where fast vias cross. Without them, ten cavity modes within 5 % of the clock's harmonics were driven hard. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## Differential pair skew and twist

**Check every differential pair for a twist before routing** (DroneChirp, 2026-11-26)

- **A coupled pair can't untwist without a crossover.** (DroneChirp, 2026-11-26)
  - On both DroneChirp boards, pad geometry alone twisted many pairs: P west of N at the connector, but east at the DC
    blocks. The pod had all four transceiver lanes twisted; the ECP5 had 15 pairs.
  - The routers had been forcing the legs apart, and every DRC passed.
  - The left and right order survives every bend. Turn the chip so that its line side faces the jack, deal out equal channels, and twist with two vias
    only where nothing else helps. (a private radio project, 2026-12-30)
- **Walk each pair's pads, station by station, and record which side P is on** (a script, before the first routing
  pass). Then fix it in the netlist (DroneChirp, 2026-11-26):
  - swap P/N at a DC block, and invert the transceiver's polarity bit;
  - or swap the channels of a symmetric part (pass-gate muxes, ESD arrays, a mirrored bottom-side buffer whose input
    and output swaps cancel);
  - or use a planned via crossover, where the signal's absolute polarity or phase matters and the frequency is low.
  - USB can't be inverted, so use the connector's other D+/D- pad couple.
- **Check that each pair's two DC blocks sit side by side.** On the ECP5, each RX pair's blocks were 22-26 mm apart. (DroneChirp, 2026-11-26)
- **Match differential pairs in delay, not length, and keep both legs on one layer class.** Outer and inner layers
  differ by about 0.9 ps/mm (eps_eff 3.45 against 4.4 on JLC 7628); the board-to-board eps_eff spread alone gives
  10-25 ps when one leg has inner copper the other lacks. A length-matching tool reported 0.00 mm on a pair that was
  35 ps apart, and two data lanes were never in its list at all (100 ps, 0.38 UI). Put every pair in the matcher,
  and gate the release on a delay-based skew check (about 2 % of the period). (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## Clocks, switching noise and EMC

- **Clocks:** inner layers between planes, away from board edges and connectors,
  series-terminated at the source, one load per output (or a fan-out buffer), nothing
  routed under a crystal or oscillator, a ground guard round the crystal. Clock jitter
  caps an ADC's SNR at −20·log10(2π·f_in·t_jitter). **Make "nothing under an oscillator" a check of the finished
  board:** the router had taken an I2C clock, written all the time, under the very oscillator it tunes and 0.15 mm beside
  a transceiver's reference clock; three reviews passed it. Take the area between the middles of the part's lands, allow
  ground and its own nets. (ECP5-white-rabbit, `cans` in `tools/check_board.py`, 2026-12-29, Kimi K3's review)
- **Simultaneous switching:** spread a wide bus over banks with enough ground pins, and
  terminate it.
- **EMC:** every cable is an antenna.
  - Keep fast lines away from connectors and board edges, and filter whatever leaves the
    board at its connector.
  - Stitch the edges of ground pours with vias no more than λ/10 apart at the highest
    frequency of concern (in FR4, about 6 mm at 2.4 GHz); λ/20 is the goal where there is
    room ("Stitch the pours", `guide/rf/lines-launches-and-layout.md`).
  - Plane-pair cavities resonate from c / (2·√εr·length) up: about 720 MHz on a 100 mm
    board. Stitching and decoupling along the edges damp them.
  - The "20H rule" (pulling a power plane back from the edge) shows little measured
    benefit on ordinary stack-ups; do not count on it.

## FPGA outputs and banks

- **The attributes of an FPGA's hard blocks are part of the schematic: list each against the circuit at its pins**
  (ECP5-white-rabbit, 2026-12-24). The board brings both reference clocks to the ECP5's EXTREF pins through 100 nF; the
  bitstream had `REFCK_DCBIAS_EN` off, carried over from a build made before the board existed. Every clock met its
  timing, every port was on its ball, and the inputs would have had no level of their own at first light. A reviewer
  who read board and gateware together found it; the earlier board of the same family sets the bit for the same
  circuit. Coupling, termination, bias and reference selection go in one table that the pin check reads.

- **An output's "standard" does not tell you what kind of source it is.** The FPGA maker's own IBIS models show its
  LVDS outputs to be 40 ohm voltage sources, not current sources. That turned a doubtful idea (several pairs joined
  as a multi-level driver) into a plain resistor network that could be solved, and it also showed that joining them
  directly would put 12 to 21 mA through one leg. The IBIS files ship with Vivado
  (`data/parts/xilinx/<family>/public/ibis/`): a pin's DC tables can be read with forty lines of Python. (CostasLink-FMC, 2026-11-25)
- **Put each latency path in one FPGA bank, and time the crossing where it cannot be.** On UltraScale+ and Zynq-7000
  a path between neighbouring banks cost 0.1 to 0.4 ns by the tools; rev A's crossing of the die cost 3.5 to 4 ns.
  One FMC site of a ZCU102 spreads LA17 to LA29 over three banks: print the bank of every pin of every site before
  grouping signals. (CostasLink-FMC, 2026-11-25)
- **An LVDS output was no slower than a single-ended one** through the same logic, on every FPGA tried, by the
  tools. (CostasLink-FMC, 2026-11-25)
- **Several identical sources that are always on make equally spaced levels, whatever their source resistance.**
  Four LVDS pairs joined through a resistor each give five levels straight to 0.5 % by the maker's models, because
  every level sees the same network. Without the series resistors a pair opposing the other three would carry 12 to
  21 mA. An UltraScale LVDS driver has its 100 ohm internal termination on while it drives (UG571). (CostasLink-FMC, 2026-11-25)

- **On an ECP5 the clamps to the bank's supply are always there on the left and right banks, and off by default on the top and bottom ones and bank 8.** Memories read through
  those banks overshoot into nothing: `CLAMP=ON` in the pin file switches them on, and nextpnr knows it. Look the banks up before writing "the clamps take it": the first
  draft of that sentence named the wrong banks. (Lattice FPGA-DS-02012, sysI/O; a private radar receiver board, 2026-12-23)
- **A line simulation that marks lines without failing the build is read once.** 26 of 127 were marked "beyond the rails", and the build said that every check had passed, until a reviewer asked.
  Give the check a limit and a list of accepted lines, each with its reason beside it. Series resistors ended most: 47 ohm even at the receiver's end of a 100 mm line took
  0.9 V of overshoot to 0.4 with the edges as fast, where halving the drive made them twice as slow. (a private radar receiver board, Kimi K3.1 Pro's review, 2026-12-23)

## Straps and safe idle states

- **Straps against an FPGA that is still configuring.** A PHY or other chip that
  leaves reset while the FPGA configures samples its straps then, and the FPGA's
  configuration pull-downs (every unconfigured ECP5 user I/O, up to 150 µA) beat a
  chip's internal pull-up. Every strap that must read 1 gets an external resistor
  (4.7 k), and so does every strap the vendor says needs one (Realtek §7.8). ECP5 build
  31 had RXDLY and PHYAD0 on internal pull-ups only.
- **A control whose idle must be safe rests where an absent host leaves it** (CostasLink,
  2026-10-10, Response 15). An unpowered host clamps its pins near 0.6 V through their ESD
  diodes; a configuring one may pull them up (the Zynq's configuration pull-ups, 10 k at the
  strongest) or down (the ECP5's). A pull-up cannot hold a line high against the first, so
  the safe state must be LOW: make the line active-high (TX_EN, not TX_DIS), give it a
  pull-down that beats the configuration pull-ups (1 k: 0.35 V against a 74LVC's 0.8 V),
  and invert on the board when the chip's pin is active-low. CostasLink's TX_DIS sat on a
  100 k pull-down into the ADL5375's DSOP, which transmits "when grounded or floating", and
  the board has its own USB-C supply: the modulator ran, the synthesizers still programmed,
  whenever the PYNQ was off, booting its base overlay or loading another one. Ask of every
  line the host drives: what does it do with the host off, configuring, and running somebody
  else's overlay? Latch enables want a pull-down too, so a floating LE cannot load a word.
- **A dual-supply translator's control pins belong to one side.** Its enable and direction pins are referred to one
  supply and "must be driven to a valid level", and nothing says they may be driven with that supply off. Drive an
  enable across domains with an open-drain gate and a pull-up to the pin's own supply. (CostasLink-FMC, 2026-11-25)
- **A line that must rest off needs its pull-down on both sides of a translator**: before it, to beat an unconfigured
  FPGA's pull-up (2.2 k here), and after it, for when the translator is disabled. (CostasLink-FMC, 2026-11-25)
  **Put the pull-up's worst current into the model's rule,** not only into a note: DS925 gives up to 0.12 mA at 1.8 V on UltraScale+, DS187 0.22 mA on a Zynq-7000. The next revision had 10 k at seven such lines,
  and the rule passed them, because it took a pin without a driver for no current at all. (rev C, 2026-12-29)
  A line that two boards take turns on cannot pass a push-pull shifter by being "let go": that takes shifters with an output enable, and a line that
  carries it. It showed only when the voltages of both boards stood side by side. (a private radio project, 2026-12-30)
- **A logic chain between an unconfigured FPGA and a jack needs its own off state.** A flip-flop on a running 250 MHz clock retimed the FPGA's LVDS. Before
  configuration its two inputs sit at one bias voltage, so it would clock noise out of a jack meant for a Pockels cell. DONE now enables the buffer behind it.
  Then read what "disabled" means: this buffer (LMK00105) lets its output float, so the next input needs a pull-down, and it swallows the first two pulses after
  it is enabled, so the gateware sends two short ones first. (ECP5-white-rabbit, found by an outside review, 2026-12-24; by the sheet, not measured)
- **A strap resistor's limit is in the configuration guide, not in the pin's logic levels.** An ECP5's CFG pins want less than 500 ohm to ground
  (TN-02039, 4.6.1); 1 k had passed every check of levels. Put each strap's limit in a table the build reads. (ECP5-white-rabbit, 2026-12-24)
- **A line that two boards pull low must never pass a push-pull level shifter.** Its output drives the line high while the other board
  pulls it low, and the two fight with some 30 mA. A transistor with a low threshold, its gate on the lower supply, passes a low level both ways. Found by reading the
  other board's notes: neither schematic shows it alone. (a private radio project, 2026-12-30; computed)
- **Let the cable choose the voltage of a level shifter.** With the shifter's far supply on a pin of the connector, one board served a module with 1.8 V logic and one with 3.3 V,
  each through its own cable, and there was no jumper to forget. (a private radio project, 2026-12-30; drawn, not built)

## SD and eMMC storage

- **SD speed classes are guaranteed per bus mode.** On the 3.3 V high-speed bus (25 MB/s raw), only Class 10's
  10 MB/s is guaranteed. U3 and V30 need UHS-I's 1.8 V signalling, which LiteSDCard (4-bit only) does not have. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - Size the recording rate to the guarantee of the bus you actually run.
- **A removable card plus a soldered eMMC behind one controller and a pin mux** gives a field-swap medium, a day's
  capacity, and a fallback for a socket that misbehaves. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
