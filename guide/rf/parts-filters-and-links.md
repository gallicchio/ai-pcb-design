# RF parts, filters and synthesizers

## Matching, RF parts and test ports

- **Always leave a tuning network and a test port:** a pi (shunt-series-shunt) footprint
  set between radio and antenna, fitted 0 Ω and DNP at first, and a U.FL or a switch
  connector (Murata MM8030) to measure S11 and conducted power. Tune it on the bench with
  a NanoVNA.
- **Parts:** C0G capacitors, high-Q wire-wound or thin-film inductors (Murata LQW/LQP),
  self-resonances well above the band, and the makers' S-parameter models in the
  simulation (Rosenberg).
- **Crystals:** the radio's ppm budget sets the crystal (Espressif asks for 40 MHz
  ±10 ppm). Load capacitors from C_L = C1·C2/(C1+C2) + C_stray, with 2-5 pF of stray.
  Close to the chip, guarded, nothing routed under it.
- **An ESD / DC shunt on a microwave line must stay inductive across the band.**  Use a wirewound part
  whose self-resonance is above the band (CostasLink: LQW15AN6N8, 6.8 nH, ≥ 6.0 GHz, 400 Ω-1.5 kΩ across
  4.9-6 GHz, ~0.05 dB).  A multilayer 0402 of the same value (LQG15HS: 3.4-4.5 GHz) is capacitive there.
  - Put it on the jack's side of the DC block, so it drains the cable's static.
    Ask it of every antenna jack by name: a head's two transmit jacks had only a block, though its receive jacks had their coil.
    10 k in 0402 on the line, In1 open under it, does it too: 41 dB of return loss at 5.8 GHz, 47 without. (DroneSAR, solved, 2026-12-29)
  - Anchor it by hand on the line.  A rule placer stood it 4 mm off, a stub that would detune the line
    once fitted.  Keep any stub under ~0.05 of a wavelength.
- **Read the gain block's P1dB at the operating frequency, for the largest constellation
  point.** The ADL5611's P1dB is 21 dBm at 900 MHz and 12.8 dBm at 5.8 GHz. That is
  where CostasLink's corner points land when the axis point is 9.8 dBm.
- **Weak capacitive ports beat buffers in a crowded tile.**  Two coupled LC tanks read through 2.2 pF into the host's
  50 ohm inputs (about -43 dB at 10 MHz) need no op amp, no bias and no power, and load the tanks less than a buffer's
  input would: the cavity's coupling antennas, on a board. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **Two single-direction couplers back to back make a dual directional coupler.**  Each is used in the direction its
  datasheet specifies ("bi-directional: no"), its isolated port in 51 ohm: FWD from the first, REFL from the second. (AMOD and RF-MOD, 2026-10-28)
- **A step attenuator can have switches and SPI at once.**  The PE43711's direct parallel mode (P/S low, LE high) is
  pSemi's "ideal for manual control": an 8-way DIP (way 1 drives P/S for SPI, ways 2-8 the bits), 100 k pull-downs on
  every bit and P/S, LE pulled up by 100 k so a floating FPGA pin leaves the switches in charge.  In serial mode the
  parallel pins must be low (every bit off).  The chip still needs its 3.3 V: switches do not make an active switch
  array passive. (AMOD and RF-MOD boards' back panels, 2026-10-28)
- **A pad is only its rated attenuation when it is loaded by its rated impedance.** (GPSDO-PYNQ-Z2 and DroneChirp-TXR, 2026-11-24)
  - A 50 ohm, 6 dB pi pad in front of a 2 k input presents 81 ohm and gives no attenuation at all: 0.49 E at the pin,
    against 0.50 E for a bare 50 ohm termination.
  - Design the pad for the load it really has. A pi of 150 / 37.4 / 37.4 gives 50 ohm in and -6 dB into a high
    impedance.
  - Check every input's level twice, at the jack and at the pin, as the GPSDO board's handbook does.
- **A PA's bias pin is part of its rating.** The PMA3-83MP+ is characterized with 1.7 V on Iadj (139 mA); grounded,
  as a quick reading of "single supply" suggests, it draws 63 mA and its compression point is not the sheet's.
  Derive the bias from the PA's own switched supply, so it goes when the supply does. (CostasLink-FMC, 2026-11-25)
- **The makers' own application circuits are the first source for RF values.** Choke values, input shunts (an
  18 nH from the PMA3-83LN+'s input to ground) and 100 pF blocks came from them; the values remembered from
  rev A (6.8 nH chokes, 2.2 pF blocks) were not what the makers draw. (CostasLink-FMC, 2026-11-25)
- **A bias tee's RF bypass belongs at the RF choke's cold end, judged with its mounting inductance; a capacitor at
  a power choke's cold end can make things worse.** A reviewer and a verifying agent both asked for 10 pF at the
  cold end of each mast feed's 1 uH (a molded power inductor), and I listed it as a fix. A swept model
  (CostasLink-FMC `sim/bias_tee_leak.py`) said otherwise. In the band the 1 uH is a lossy sub-pF capacitor, so it
  isolates almost nothing, and a capacitor behind it, with the 0.6 to 1.4 nH of its pads and via, resonates with
  it. That left the median unchanged and made a third of the cases worse, by up to 16 dB. The real weakness was the
  100 pF at the 6.8 nH's cold end, hung on 1.2 mm of 0.10 mm track: j40 ohm in the band. That let -15 to -48 dB of
  the carrier onto the feed's copper, and the two feeds join through their eFuses, a second TX-to-RX path. Place
  that capacitor at the RF choke's pad on wide copper (two in parallel, each with its own via), keep the power
  choke for low frequencies, and leave a feed's choke unfitted where the feed is not used. Before adding an RF
  part a reviewer proposes, model it over its parasitics. (CostasLink-FMC design review round 1, 2026-12-16)
- **Two gain stages on one supply rail are one circuit: ask whether the pair is stable with the rail as laid, not each stage alone.** Each PMA3-83LN+ of a receiver is
  unconditionally stable by its maker's files, and a review had concluded that the chain is. But the second stage's output runs through its choke, its bias strip, the
  rail and the first stage's choke back to its own input's side. The maker's circuit puts 10 pF and 10 nF at the choke's cold end, side by side; here the 10 pF stood at the
  choke and the 10 nF 10 mm further on. That strip and the 10 pF are a parallel resonance near 800 MHz, where the parts have 21 dB each and the antenna is anything.
  - Computed with the makers' six files and the meshed copper: the pair's mu fell to -0.22 at 755 to 915 MHz (stable into any load needs over 1). **1 nF in place of the 10 pF: 1.037, as good as a perfect rail.** 100 pF only
    moved the resonance to 290 MHz; 4.7 ohm toward the rail was not enough by itself.
  - Above a few GHz an 0402 is an inductor whatever its value, so the larger one costs the band nothing.
  - How to ask: one two-port from the first input to the last output with the bias network joined, mu or mu' from 10 MHz to the part's last gain; the outer ports are the antenna's and the load's.
    (CostasLink-FMC `sim/aslaid/rail_loop.py`, a gate that plants the 10 pF at each run, 2026-12-29; computed, not measured)
- **"Absorptive" is a claim about a switch's throws. Look for what its common pin shows when nothing is selected, and which control code gives
  the state.** The PE42482's 50 ohm resistors are drawn on the throws only, so an instrument wired to a common pin sees an open when its
  route is off; and "all off, terminated" is one code of sixteen (V4 high, V1 to V3 low), not "V4 high". Hold that code with resistors, so
  that a board with no firmware is terminated, and park a common pin on a load throw from firmware. (BenchRF's pin audit, 2026-12-23; from the data
  sheet, not measured)
- **A logic buffer that drives a 50 ohm jack wants a series capacitor.** Without one it holds up the load's direct current: 30 to 37 mA where its sheet recommends 24. With 100 nF it is 17 mA either way. (DroneSAR's clock jack, computed, 2026-12-29)
- **Size a jack's blocking capacitor for the charge it passes when DC is plugged in live, not only for its corner.** 100 nF at 25 V puts 2.5 uC through
  the RF switch behind it, whose 1 kV human-body rating is 0.1 uC. 10 nF is a tenth of that and still 1.6 ohm at 10 MHz. Print "connect DC first, then
  switch it on" as well. (BenchRF, 2026-12-23; the switch's true pulse limit is not published)
  - **Between two blocking capacitors a route floats at DC.** 25 V switched on at one jack after the route was made left the switches at 12 to
    20 V in SPICE, and nothing brought it down. A check of DC before connecting does not see it: watch it afterwards too, or give the line a
    resistor to ground. (BenchRF, 2026-12-23, simulated)
  - **A large resistor from an RF line to ground is not free: its pads are a capacitor.** 10 k costs 0.02 dB as a circuit. As an 0402 with a
    0.2 mm track, its pads beside the line were about 0.1 pF and took the jack's return loss at 6 GHz from 14.6 to 9.8 dB. With
    its first pad centred on the line, no track, and the next plane open under that pad it cost nothing. Solve the footprint before laying it.
    (BenchRF, 2026-12-23, solved in 3D)
- **An ESD diode at a jack with a blocking capacitor goes on the chip's side of the capacitor, at 0 V DC.** The jack can then carry DC up to
  the capacitor's rating, and the whole +-15 V of an ESD103-B1-02EL is there for the signal (+30 dBm is 10 V peak). On the jack's side, 12 V of
  bias would leave 3 V. (BenchRF, 2026-12-23; from data sheets, not measured)
- **Ask of every RF pin what it sees at DC, and check it with a script.** Many mixer, amplifier and modulator inputs hold
  their own bias and their data sheets ask for a series capacitor. A resistive pad or splitter to ground, or a filter or balun
  that passes DC, takes the bias away and the stage is dead. ERC, pair checks and RF simulation see nothing: two boards had
  three mixer pins grounded that way. One was the unused arm of a splitter, ended in 50 ohm on the variant that did not need it;
  on the other variant that arm ended in a capacitor. The other pin had its capacitor in one leg of the balun only.
  - The check walks each pin's net through resistors, coils, ferrites, stubs, transformers' joined windings and filters that
    pass DC, and stops at capacitors. It lists pins that must reach nothing, and pins that must reach ground (a PIN limiter's
    return, a demodulator with ground-referenced inductors). Run it on every variant. (a private radar receiver board, 2026-12-23)
  - **Let it list the pins that nothing holds, too.** A transmission-line balun (ETC1-1-13) is drawn like a transformer with pin 2 at ground,
    but its wires run 1 to 5 and 2 to 3: pin 1 goes on to a capacitor. So the common pin of an RF switch, which must be "DC blocked
    or held at 0 VDC", floats on two boards and is charged to about 2.4 V at power-up. 10 k to ground cures it. (DroneChirp, 2026-12-24, found in review; not measured)
- **Solve the copper as laid before ordering a radio board, even where every match was computed.** On paper a mixer wanted 0.8 nH a side and 0.3 pF.
  The 4.4 mm of track between its balun and its pins already did that work, so with the parts added the solved board lost 5.5 dB, and with links and no
  capacitor 0.2 dB. A data sheet's 0.5 pF at an amplifier's input belonged to the maker's own pads: on this board 0.3 pF is right, and 0.5 costs 0.3 to 0.7 dB at each of
  four amplifiers. Put a port at every pin and at every part whose value may change, so that values are tried afterwards in seconds.
  (RabbitEars, 2026-12-24; openEMS, not measured.)
- **Rate the next chip against an amplifier's table at your supply, plus saturation:** +18 dBm noted, +20 true; a 3 dB pad did not protect. (CostasLink-FMC, 2026-12-24)
  Again: a stage that saturates at 22 dBm before an input that bears 19 needed a pad, found by assuming a wrong level at the first input. (a private
  radio project, 2026-12-30; computed)
- **Read a maker's whole product table before giving up a family.** In one family of power switches the one-to-two settles in 9 us and the one-to-four
  in 1.2 us, at the same power. A one-to-four used as a one-to-two solved the timing. (a private radio project, 2026-12-30; from the data sheets)
- **Read the footnotes under a balun's power rating, and treat the figure as an absolute maximum.** MABA-011131 is listed as "2 W". Page 2 of its data
  sheet makes that an absolute maximum, at +25 C only, measured at 2.4 GHz, and advises against sustained use near it. Most chip and wound baluns are
  0.25 to 1 W; three were found for 2 W from 400 to 1300 MHz at 1:2, none with any margin. (a private radio project, 2026-12-30; from the data sheets)

## Front ends: protection, detectors and gain

- **A single PIN limiter diode needs a way back to ground for its direct current.** Without it the current that the diode makes from the signal
  charges the coupling capacitor, the diode's bias goes, and it stops limiting. A coil to ground beside it (330 nH for 300 to 1300 MHz) carries the current.
  (a private radio project, 2026-12-30; found on a second reading of the circuit, not measured)
- **A small directional coupler loses 6 dB with each octave downwards.** One trip level for a range of 4:1 in frequency therefore needs an equalizer
  between the coupler and the detector: 200 ohm and 2.2 pF brought a slope of 10 dB down to 1.7. (a private radio project, 2026-12-30; computed)
- **A log detector's enable pin may not stand above its supply, and enabling it gives a false peak.** Do not switch an AD8314 off to save a few
  milliwatts if its output drives a latch. (a private radio project, 2026-12-30; from the data sheet)
- **Judge a band's low-pass filter at twice the band's lower edge,** where its lowest second harmonic lies, not at a typical frequency. For 400 to
  540 MHz that is 800 MHz, and two filters with neighbouring numbers gave 22 dB (LFCN-530+) and 45 dB (LFCN-490+) there. (a private radio project,
  2026-12-30; from the makers' data)
- **No front-end filter removes the image of a receiver with a low intermediate frequency.** The image lies 0.5 to 5 MHz from the signal. Leave the
  filter bank out of the image budget: the chip's own rejection is all there is. (a private radio project, 2026-12-30)
- **Behind enough gain, an amplifier and a star of resistors can replace a transformer splitter.** For four receivers it added no more than 0.75 dB
  to the noise figure, kept 24 dB between the ports, worked from 100 MHz to 3 GHz, and used parts from any shop. Ahead of the first
  amplifier its 12 dB would be a disaster. (a private radio project, 2026-12-30; computed)
- **The gain slopes of cascaded amplifiers add up.** Two parts that each lose 6 to 7 dB from 350 to 1100 MHz leave far too much gain at the low end. A
  matched equalizer that takes 4 dB off there costs less overload margin than a flat pad. (a private radio project, 2026-12-30; computed)
- **Write a limit for the place where it is measured, and ask whether that value can occur there.** "Bypass the amplifier above -5 dBm at the antenna"
  came from the amplifier's data. The radio chip that has to notice sits behind 9 to 19 dB of gain and reports nothing above 0 dBm, so it could never
  have seen it. The limit is now -3 dBm at the chip, -22 to -15 dBm at the jack, and the bypass comes somewhat early. (a private radio project,
  2026-12-30; from the data sheets)
- **One pair of Schottky diodes to ground is not a clamp for 0 dBm.** At +17 dBm it let 7 to 10 dBm through. Two pairs with a 6 dB pad between them
  held -0.2 to -2 dBm. (a private radio project, 2026-12-30; solved in time)
- **Where one set of band lines sets two filter banks with different edges, check every channel against both banks, in both directions.** Three lines
  went to transmit filters with tops at 415, 600, 870 and 1300 MHz and to receive filters with 470, 694, 790, 960 and 1300. Sending was right. While
  listening, the received signal passes the transmit filter too, and 487 of 999 channels would have been cut, or 829 with the other bank's code. No
  check of a single board sees it, since each board obeys its own table; ten lines of Python that count channels do. The cure was gates at the
  connector that give the listening code while transmit-enable is low. (a private radio project, 2026-12-30; found in the netlist)
- **Say what a level is measured against.** 512 rms on I and on Q is 12 dB below full scale on each axis and 9 dB below a tone that fills both. The
  first level plan mixed the two and was 3 dB too pessimistic. (a private radio project, 2026-12-30; computed)

## Amplifiers: output match, stability and heat

- **Design the output match and the filters behind it together, for the least heat at the power that is used,** not for saturated power. (a private
  radio project, 2026-12-30; simulated)
- **A maker's load-pull figures may be simulated: compare them with its measured boards, and derate.** One transistor's were 0.6 to 1.6 dB too high in
  power and up to 1.37 times in efficiency. (a private radio project, 2026-12-30; computed)
- **Bound an optimiser to the load contours that were measured, and count the points outside.** It will use data beyond the measured range if it is
  allowed to. (a private radio project, 2026-12-30; simulated)
- **Judge stability at the transistor, with its networks attached, and from 10 MHz.** A low-noise amplifier could have oscillated below 200 MHz with a
  bad antenna: a stability factor of 0.81, where it must be above 1. A resistor of 51 ohm at the end of its supply coil, which only low frequencies
  see, brought it to 1.22. (a private radio project, 2026-12-30; simulated)
- **A zener diode that guards a gate goes behind the RF resistor, not at the gate:** its capacitance would sit on the signal. (a private radio
  project, 2026-12-30; simulated)
- **Compute the heat path under a power transistor before choosing the stack-up.** From a pad of 3.4 x 4 mm to the plate under the board:
  - 56 plated holes of 0.3 mm through 1.6 mm: 4.4 C/W; through 0.8 mm: 3.0. Filling the holes with paste changes little, since the plating carries the
    heat.
  - A copper slug in a plated slot: 0.94. The slot has round ends and must be longer than the hot pad: 1.4 to 1.8 C/W became 0.92. Cut the slug's stem
    to the measured thickness of the boards that arrive, and ask the fab about plating a slot of that size (3.8 x 5.6 mm) first.
  (a private radio project, 2026-12-30; conduction solves, not built)
- **A chip load's 20 W is a promise about its lower face, not about the board.** The data sheet's 20 W hold up to 100 C at the mounting face. On 18 vias
  through 1.6 mm that face passes the limit at a few watts; on a copper slug it holds 16 W. Solve the heat path before believing the number in the part's
  name. (a private radio project, 2026-12-30; conduction solve)
- **Ask of every amplifier what it does into the antenna's worst mismatch at any phase, and whether its sheet says.** Many do not. What can be computed:
  how much the losses in between hide (2 dB each way turn a VSWR of 2.8 into 1.9), whether the supply power alone stays inside the heat limit, and
  whether the reflected-power trip parts the worst antenna from an open jack with room for its own spread ([fuses and
  limits](../power/fuses-and-limits.md#limits-beside-limits)). (a private radio project, 2026-12-30; computed)

## Lumped filter design and layout

- **A switch behind an antenna has three power limits: with both supplies, with one, with none; and the sheet gives them at 2 GHz.** An ADRF5019 stands 35, 27 and 23 dBm; at 9.4 GHz its curve takes 3 dB off, so keeping
  only +3.3 V alive in standby bought 1 dB, and an always-on -2.5 V from a charge pump 9. Ask what shines on the antenna while the radio sleeps. (a private radar receiver board, 2026-12-29)
- **Make a multi-throw switch pair's geometry do the decoding.** (DroneChirp-TXR, 2026-11-22)
  - Two SP4Ts face each other across a filter bank, one turned 180 degrees from the other. Each row then meets the
    second switch on the throw whose code is the bitwise inverse of the first's (ADRF5040: RF1<->RF4, RF2<->RF3).
  - One dual inverter decodes it.
  - Draw the throws on the sheet in the board's row order, using a second symbol drawing of the same part, so the sheet's
    rows match the board's.
  - Two equal switches whose pins run in the same turning direction cannot be joined by their n lines on one layer. Either one line crosses (a 50 ohm
    line through two vias), or one control bit is inverted (there a transistor and two resistors). Look at it while the parts are chosen. (a private
    radio project, 2026-12-30)
  - Then walk through all codes on the netlist: both switches must name the same filter for each. (a private radio project, 2026-12-30; netlist check)
- **A filter switched between bands has to be refitted with the switch in it.** (DroneChirp-TXR, 2026-11-22)
  - The high-band ladder fitted alone lost 5.1 dB in band once two PE4259s and 2-3 mm of line sat in the cascade.
  - Refitting nine values brought it back to 3.2 dB.
  - The switches' measured S-parameters showed the idle port is a 6 ohm short to ground, not an open, which changed the
    predicted leak around the idle path.
- **A narrow stop band inside a wide pass band needs a tapped resonator:** a coupling capacitor into an L-C tank to
  ground. A plain series L-C needs 0.4 pF, whose +-0.05 pF moves the zero 5-6 %; the tapped form keeps the
  capacitors at 1-3 pF and the zero within +-1.7 %. (DroneChirp-TXR, 2026-11-22)
- **Real coils and capacitors stop filtering above their resonance: look at the fifth harmonic, not only the second.** Band filters of 5 mm air coils
  and 0805 capacitors came back to 4 dB of rejection there. One low-pass common to all bands, merged with the amplifier's output match, cures it. (a
  private radio project, 2026-12-30; simulated)
- **Parts within +-5 % act like a band shifted by +-5 %: leave that much at both edges.** Then run a hundred random boards: on the worst one a second
  harmonic was at -59 dBc against a goal of -62. (a private radio project, 2026-12-30; simulated)
- **Choose coils that two makers build to one outline, and use two side by side where the network needs a value that only one makes.** One outline had
  5, 8, 12.5 and 18.5 nH from both; 2.5 and 4 nH are two of 5 and two of 8 in parallel, which also share the current. Then check that they are drawn
  in parallel: see [compare the drawn circuit with the circuit that was
  simulated](../schematic/checks-and-resting-levels.md#pin-checks-and-netlist-walks). (a private radio project, 2026-12-30; outline drawings compared)
- **A ladder of resonators hanging off a row needs its sides tracked.** Track where each side of the row is free
  again, stack a resonator's tank under its branch, and alternate sides junction by junction. A one-sided row of nine
  stacked resonators ran 35 mm; alternating sides brought it to about 25 mm. (DroneChirp-TXR, 2026-11-22)
- **Never leave an RF filter's shunt arms to the autorouter.** DroneChirp-TXR's post-layout extraction (sim/PATH_MODEL.md)
  found the router had joined the L-band and broadband rows' arms to their nodes through 8-11 mm of 0.15 mm track,
  some by B.Cu and two vias. That added 3-6 nH to arms of 1.5-4 nH, put -40 dB holes in the pass band and moved the
  GNSS notch from 1585 to 1400 MHz. The fix: each arm stands perpendicular to the row, centred on its node, its
  signal pad 0.35 mm from the line, tied by planned copper with a ground via at every ground pad (gen/placement.
  compact_row, gen/routes.row_ties). A node with two arms gets one each side. (DroneChirp-TXR, 2026-11-22)
- **Extract the layout and refit before ordering.** Even with every arm tied, the pads (0.11 pF an 0402, 0.22 pF an 0603),
  inductor lands (0.1-0.3 nH) and per-part ground vias moved that GNSS notch 185 MHz. The lumped design had none of them.
  Fit the filter values through a model of the copper as laid, not the schematic. (DroneChirp-TXR, 2026-11-22)
- **Before believing a filter bank, leave all its parts out and solve what still gets across.** That floor of copper and air bounds every filter that
  will ever stand there: -57 dB up to 2.6 GHz, -50 dB up to 3.9 GHz and -22 dB above 4 GHz for four filters of 40 mm side by side, 10 mm from row to
  row. (openEMS; a private radio project, 2026-12-30; simulated)
- **A row's arms set the rows' spacing.** A PS arm (L then C collinear) or a PCT fork reaches about 4.6 mm from its
  row's centre with its via; facing rows at the same node pitch need 9.2 mm plus clearance. Budget it in the floorplan
  table (gen/bank.py), not afterwards. (DroneChirp-TXR, 2026-11-22)
- **An RF switch's control pins can face into its own bank.** The ADRF5040's VDD, VSS, V1 and V2 sit opposite its common
  port, so with RFC toward the source they point into the filter rows. Plan their escape: fan-out vias straight below,
  and the 100 nF and 100 pF on the bottom underneath. (DroneChirp-TXR, 2026-11-22)
- **A standard on a switch throw is seen only from that switch's common pin: draw which way each calibration standard
  faces.** A bench matrix's plan put a short, an open and a load on spare throws of each board-port switch, and said
  the analyzer could be re-calibrated through the route. That switch's common pin faced the board. The standards
  therefore faced the board, and the analyzer could never have seen them. Reading how an open electronic calibrator
  places its standards (on each port's own switch, facing outward), and then tracing one route pin by pin, showed it.
  The fix is a second switch at the board port whose common pin faces the analyzer; it costs 1.1 to 1.4 dB at 6 GHz
  on every route (PE42482 data sheet, typical). The check is that trace: from the instrument, the signal must reach
  the standard through commons and selected throws only, never from one throw to another. (planning a bench switch
  matrix, 2026-12-22; from planning, before any board)
- **Every throw of a switch that follows a power amplifier ends in a part that can take the amplifier's power, or the
  logic refuses that state.** A four-throw transmit switch had two antennas, a dummy load of two 0805 resistors, and a
  spare throw ended in one 49.9 ohm 0402 "so that it is terminated". An 0402 is a sixteenth of a watt; the amplifier
  puts 0.12 W into it at the setting the dummy load was allowed, and 0.30 W at the lowest setting allowed anywhere.
  The interface called the state "a spare throw, 50 ohm" and no rule named it, so the controller would have switched
  the amplifier on there if asked. Size the termination for the power (several small parts sooner than one large
  one above 2 GHz: the ladder, below), or leave the throw out of every table of states; on a laid-out board the cure is one term in the gate that enables the amplifier, the same
  refusal in the driver, and the rule in the model the controller is tested against. Show the test failing first:
  asked for sweeps on that throw, the logic sent eight before the change and none after. For each state of each
  switch ask what it connects and what that may dissipate, the unused states too.
  (DroneSAR-C, 2026-12-24; found by a walk of every path, simulated, nothing built)
  **Ask the same of every receive input: what does it bear in the state it is really in when the other unit sends,** states that nobody uses included. One
  path ended in a 0.1 W resistor in one state and in a limiter in the other, 10 dB apart. (a private radio project, 2026-12-30; found by walking the states on the netlist)
- **Above 2 GHz a resistor to ground is not a load: build a dummy load as a ladder of small ones, and solve it on its own
  copper.** Every resistor to ground carries about 1 nH in its body and its via, 38 ohm at 5.8 GHz, and its land is a
  capacitor. Two of 100 ohm in 0805 side by side, 1.3 mm from a transmit switch, returned **3 dB** at 5.8 GHz (9 ohm,
  not 50); opening the first ground under their lands gave 5.5 dB, four of 200 ohm in 0402 gave 8 dB. **Five 0402 in a
  ladder (200 to ground, 16.5 in the line, 100 to ground, 22 in the line, 49.9 to ground) over opened ground: 21 dB**, with
  no part taking more than a quarter of the power, four of the five values basic parts at JLCPCB, and no more room than
  the pair. The wave has lost most of its power before it meets the last resistor, so that one's faults hardly show. Choose
  values with a small circuit (1.05 nH a resistor, 0.07 pF a land, fitted to a solve of the simpler load), then solve the
  drawn board. No gate had asked: the circuit's check sees 50 ohm at DC. Ask every termination on an RF net for its
  return loss at its own frequency. (DroneSAR-C, 2026-12-28; solved in openEMS, nothing measured)
- **A filter's data sheet holds on the maker's test board: give its lands the same capacitance to ground, not more and not
  the least.** A 9 W ceramic low-pass (LFCN-6000+) has end lands of 1.80 by 1.04 mm. On the maker's board, named on the data sheet
  (0.508 mm of RO4350B over solid ground), such a land solves to 0.105 pF; on a six-layer board with ground 0.21 mm down it was 0.48 pF,
  and the amplifier in front of it saw 8 dB of return loss where the filter alone has 19. The first ground opened under
  each land and 0.10 mm round it, over a whole second ground, gives 0.098 pF and 17 dB; with 0.20 mm round it 0.077, which is not
  better but another filter. Set a row of ground vias between the two openings, or they are a way round the filter at the
  harmonic (-37 dB without, -47 with). The drawing for this is usually a line of small print: "Demo Board TB-270, Suggested PCB
  Layout PL-137". (DroneSAR-C, 2026-12-28; both boards solved with one script, nothing measured)
- **A power written as an attenuator setting is one typical board's: sum the chain at each stage's minimum and
  maximum before a limit is a number in the firmware.** "4 dB is 250 mW" came from typical gains. The amplifier's
  data sheet gives 29.5 to 36 dB at 5.8 GHz (32 typical), the buffer before it a minimum 3.1 dB under its typical
  and the oscillator 3 dB under its own: the same setting is 15 to 30 dBm from board to board. At the high end the dummy load takes four
  times its rating, the amplifier is at its compression point and its regulator at its limit; at the low end the
  radar is 9 dB short and nothing says why. The limit belongs to the board: measured at bring-up with an analyzer or
  the amplifier's own detector, stored in the board's memory, written to the controller by the driver. Until it is
  measured, a margin of the whole spread is kept on anything that can be damaged.
  (DroneSAR-C `docs/HEAD_INTERFACE.md` and step 7 of its bring-up, 2026-12-24; computed from data sheets, not measured)
- **A 6.35 mm ceramic notch in a filter row needs the arms on one side.** The rows hang their arms on one side (A and B
  toward the switch column, C and D away from it), so each wide part has the gap between rows to itself. Start a row a
  few mm lower (bank.ROW_Y0) when its wide part would otherwise meet the neighbour row's last arm. (DroneChirp-TXR rev B, 2026-11-23)

## Synthesizers and LO outputs

- **Give the transmit/receive switch and the modulator's mute a control line each.** Joined in one gate they leave the gateware no choice, and switching a modulator off is not free: its supply
  current steps (76 mA on an ADL5375), and on CostasLink rev A that pushed the LO by 7 to 16 ppb, measured. With two lines a slot can be muted by a zero baseband behind the switch's isolation, or
  by the disable, whichever the bench likes. Check then what the switch's closed port may take: HMC8038, 24 dBm at 105 C. (CostasLink-FMC rev C, 2026-12-26, found in a review; the choice not yet tried)
- **A synthesizer's stated output power belongs to its stated load.** The MAX2871's -4 to +5 dBm are with a choke to the supply (data sheet, note 4);
  with a 50 ohm pull-up, flat over the band, one output gives 3 to 6 dB less. BenchRF's self-test expected the data sheet's figure within 6 dB, at a
  detector whose own intercept is spread by +6 to -3 dB, and would have failed good boards on the first day. Ask such a test for a change between off
  and on, not for a level. (BenchRF, 2026-12-23; found by a review, nothing measured)
- **A synthesizer loop filter for two bands at once:** the VCO's range is fixed (3-6 GHz on the MAX2871) and the
  output divider sits outside the loop, so each band sees the loop through Kvco / N at the VCO.  Search the stocked
  values with the open-loop model over the Kvco spread and every N in use, and keep the phase unwrapped (a margin of
  350 degrees is a wrapping bug, not a stable loop). (RF-MOD and the Icepi Pmod adapter, 2026-10-25)
- **A synthesizer with its oscillator inside cannot make a wide, unbroken sweep.** The LMX2594 and its kind divide their range into
  many narrow tuning bands and recalibrate at each border, a jump in the middle of the sweep. For 265 MHz at 5.8 GHz, a separate
  one-band oscillator and a ramping synthesizer do it (HMC431 with LMX2491). Look then at the tuning voltage over temperature: 5.5 V
  hot, more than a 5 V charge pump gives, so the loop filter is an op amp on 9 V. (DroneSAR-C, 2026-12-23, from data sheets and a
  loop model; not yet built)
- **An FMCW radar's calibration path on its own board has to be chopped.** 2 ns of board and 265 MHz in 1 ms make a beat of 530 Hz, and
  the baseband's high-pass filters, there to stop the transmitter's leakage, take 89 dB off it. A switch chopping the sample at some
  500 kHz moves it into the middle of the echoes' band. Read the switch's settling time: two of the three candidates took over 1 us.
  (DroneSAR-C, 2026-12-23, computed)
- **In a homodyne radar, more transmitted power can buy only more noise, so the isolation to ask for follows the power.** The
  leakage raises the noise twice over. It carries the oscillator's phase noise, which the mixer cancels by 4 sin^2(pi f tau)
  only, tau being the leakage's delay. And the mixer is noisier beside a strong signal, which its headline figure does not
  say (ADL5380, figure 40: 15.5 dB up to -17 dBm at its input, 18.9 dB at -5 dBm). With 50 dB between the antennas, 5 ns and
  -115 dBc/Hz at 1 MHz, a receiver of 2.9 dB becomes 4.6, 6.3 and 8.8 dB at 20, 24 and 28 dBm: the last 4 dB of power buy
  1.5 dB of image. Ask for isolation of the power in dBm plus 32 dB, not a flat figure; keep antenna leads short; print the
  noise figure against power before writing that power is or is not the limit. The noise that counts is 0.3 to 3 MHz from the
  carrier, so put the fractional modulator's own noise in the loop model: -128 dBc/Hz at 3 MHz (third order, 100 MHz
  comparison), the largest part there, and left out of the first model.
  (DroneSAR-C, 2026-12-23 and the review of 2026-12-24, computed)
- **A fractional-N sweep that crosses integer boundaries draws lines at one Doppler frequency, and the start frequency chooses
  which.** Near each boundary the fraction's spur passes through the loop's band for a few microseconds. Beside an echo that
  is nothing (-77 dBc for -40 dBc assumed in band). On the leakage it is 14 dB under one sweep's noise but the same in every
  sweep, so a pass of some thousands of sweeps lifts it 20 dB over the image's noise, at the frequency set by the phase the
  fraction gathers from one trigger to the next. Make that sum a whole number and the lines fall at zero Doppler, where
  subtracting the mean sweep removes them with the leakage: for 5655 to 5920 MHz, a 100 MHz comparison and 1.1 ms between
  triggers, a start of 5654.2160 MHz and not 5655.0000. Trigger from the synthesizer's own clock or the sum does not hold.
  The other cures: a comparison frequency that leaves fewer boundaries in the sweep, and a narrower loop, which must still
  settle in the gap (a fifth of the width did not). (DroneSAR-C `sim/boundary_spurs.py`, 2026-12-24; simulated with an assumed
  spur level, to be measured)
- **LMX2491: five things its register map settles before any firmware is written.** (1) MUXout, TRIG1, TRIG2 and MOD wake
  tri-stated and the part wakes powered down, so nothing reads back until R2 and the pin's own register (R39) are written:
  "read a register first" is no bring-up step, and the host's inputs want pull-downs. (2) A ramp segment has 65,536 steps at
  most: 1 ms at 100 MHz needs the delay bit (a step every second cycle), and the increment rounds, 264.9426 MHz for 265
  asked. (3) The way back is a ramp too: a jump undershot the start by 16 MHz, out of the band, and 30 us did not (loop
  model). (4) The doubler wants a 50 % clock; an oscillator of 45 to 55 % moves every second edge by up to 1 ns, so the lock
  detector takes its wide window. (5) Lock is a pin, not an interlock: gate the amplifier's enable with it in logic. And
  write every register: the reset values in the map and in the field descriptions do not all agree.
  (DroneSAR-C, a review against SNAS711A, 2026-12-24; read and computed, not tried on a part)
- **A modulator's carrier leaks out as soon as its chain is switched on, before any signal.** -35 dBm at 1.9 GHz (ADL5385, unadjusted) and 35 dB of gain after it put
  0 dBm on the transmit jack; with 40 to 60 dB between the antennas that is as strong as the weakest pulse being measured. In a transponder, enable the transmit
  chain after the last sample of the received pulse, not at detection, and null the carrier with a constant in the DAC. Work out what the transmitter emits when
  it is on and silent, and compare it with the receiver's smallest signal. (a private radar receiver board, 2026-12-23, calculated, not yet measured)
- **Before spending cells on a splitter, look for the output the chip already has.**  Two RF-MOD tiles were resistive
  splitters (two cells each, 6 dB lost) while each MAX2871's complementary output, RFOUTA-, sat terminated in 51 ohm.
  Brought to its own jack it is a second LO at full power, 180 degrees from the first.  A part the student can buy as a
  cable accessory (Jason: "I have passive splitters") does not earn board area. (AMOD and RF-MOD, 2026-10-28)
- **Inverting one arm of a quadrature receiver is a mirror, not a rotation: re-derive every loop sign after it.** (CostasLink rev A, 2026-10-29)
  - **What happened:** CostasLink Response 10 swapped the I arm's inputs so its pair would route uncrossed. Its note said the Costas loop "locks 180 degrees round". That is true when the LO is inverted, which flips I and Q together.
  - **Why it was wrong:** with I alone inverted, sign(-I) x Q = -sign(I) x Q, so the loop's feedback sign flipped. The jumpers' default was never changed.
  - **How it showed:** a wrong sign in a loop with a sign() detector does not run away, as the bring-up text expected. It holds at the detector's jumps (+-90 degrees) with the comparator chattering, which looks like a lock.
  - **The rule:** write the loop's sign out end to end in the design notes. That means the demodulator's I/Q convention, each arm's polarity, the comparator's sense, the switch's select, every inverting stage and the oscillator's tuning slope.
  - **Check it on the bench before closing the loop:** with the loop held and the carrier on a known side of the LO, the arms' phase order (Q ahead of or behind I) gives the sign.
- **An unused differential output of a synthesizer is tied to its supply** (MAX2871), not left open. (CostasLink-FMC, 2026-11-25)
- **Before fixing the line rate of a one-bit pattern that serves as an RF source, find where every copy of its spectrum
  falls against the filters' real passbands.** The pattern repeats itself about each multiple of the line rate. For a
  5787.5 MHz carrier the nearest copy is 1.6 GHz away at 5.0 Gb/s, 425 MHz at 4.0 and 325 MHz at 3.75, where it sits
  inside every 5 GHz ceramic filter's passband, as strong as the signal. The first version of the requirements page sent
  to the sibling board's agent had listed 3.75 as working; a simulation of an hour later withdrew it. (RabbitEars,
  2026-12-23; simulated, not measured.)
- **Before paying for a quiet oscillator, ask the loop model which part is largest at the offsets that matter.** For a
  10 GHz sweep two sources were compared: an oscillator at 10 GHz (-110 dBc/Hz at 100 kHz, 1.75 W) and one at 5 GHz with
  a doubler (-97, a quarter of a watt). With the 42 kHz loop of the 5.8 GHz board, the total at 1 MHz was -112 against
  -110: both were under the reference's and the synthesizer chip's noise, which rise by 20 log N, 5 dB from 5.8 to 10 GHz.
  With the loop three times narrower the quiet oscillator gave -122 at 1 MHz and -135 at 3 MHz, the doubled one -117 and
  -128, and the largest term became the oscillator's regulator through its pushing. So the oscillator, the loop's
  bandwidth, the reference and the regulator are one choice, and the order to look in is the reverse of the price. Have
  the model print the largest contributor at each offset, not only the total. (DroneSAR-X, `sim/pll_sweep.py` with the
  oscillators' curves put in, 2026-12-24; computed)

- **Put the maker's worked example through your own loop calculation once, and keep it as a test.** A PLL script had the pump's current a radian without
  its 1 / 2 pi. Every table agreed with every other, and the loop would have run at 21 kHz with 231 fs of jitter for the 115 kHz and 161 fs
  in the documents. TI's LMX2492 and LMX2491 sheets give a filter and its 380 kHz: the
  wrong sum said 1500, the right one 377 and 372. Take KVCO from the sheet's formula for the VCO core in use, not from a line between two cores (42 for 38.5
  MHz/V). (DroneChirp, 2026-12-24, found in review; `sim/pll_loop.py` fails when the examples do not come out; no part changed, only the pump's code)
- **Ask of every clock in which phase it returns after a new lock.** A whole multiple of the reference returns in the same one (3.75 GHz from 125 MHz).
  Its 1/32 does not: that divider starts when it is released, so a pattern may sit at any whole bit (267 ps) against PPS. TI's LMX2572 sheet has the
  flowchart ("SYNC Category"). (DroneChirp, 2026-12-24, by reading)
- **Compute an analog loop's phase margin from the netlist, not from its description.** A fallback carrier loop, carried over from an earlier
  board, had lost the resistor in series with its integrator's capacitor. An oscillator is an integrator too, so that is two in a row: a phase margin of
  -14 to -30 degrees, a loop that swings and never locks. ERC, DRC and the netlist checks passed it, because every net was joined as drawn. Two resistors of 1.2 kohm put
  the zero back: 48 to 55 degrees. A gate reads the values from the netlist and asks for 45 degrees over the detector's whole range of level
  (`sim/lock/analog_loop.py`; computed; CostasLink-FMC, 2026-12-24).
