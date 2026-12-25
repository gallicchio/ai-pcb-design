# RF parts, filters, antennas and low-latency links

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
- **"Absorptive" is a claim about a switch's throws. Look for what its common pin shows when nothing is selected, and which control code gives
  the state.** The PE42482's 50 ohm resistors are drawn on the throws only, so an instrument wired to a common pin sees an open when its
  route is off; and "all off, terminated" is one code of sixteen (V4 high, V1 to V3 low), not "V4 high". Hold that code with resistors, so
  that a board with no firmware is terminated, and park a common pin on a load throw from firmware. (BenchRF's pin audit, 2026-12-23; from the data
  sheet, not measured)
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

## Lumped filter design and layout

- **Make a multi-throw switch pair's geometry do the decoding.** (DroneChirp-TXR, 2026-11-22)
  - Two SP4Ts face each other across a filter bank, one turned 180 degrees from the other. Each row then meets the
    second switch on the throw whose code is the bitwise inverse of the first's (ADRF5040: RF1<->RF4, RF2<->RF3).
  - One dual inverter decodes it.
  - Draw the throws on the sheet in the board's row order, using a second symbol drawing of the same part, so the sheet's
    rows match the board's.
- **A filter switched between bands has to be refitted with the switch in it.** (DroneChirp-TXR, 2026-11-22)
  - The high-band ladder fitted alone lost 5.1 dB in band once two PE4259s and 2-3 mm of line sat in the cascade.
  - Refitting nine values brought it back to 3.2 dB.
  - The switches' measured S-parameters showed the idle port is a 6 ohm short to ground, not an open, which changed the
    predicted leak around the idle path.
- **A narrow stop band inside a wide pass band needs a tapped resonator:** a coupling capacitor into an L-C tank to
  ground. A plain series L-C needs 0.4 pF, whose +-0.05 pF moves the zero 5-6 %; the tapped form keeps the
  capacitors at 1-3 pF and the zero within +-1.7 %. (DroneChirp-TXR, 2026-11-22)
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
  the amplifier on there if asked. Size the termination for the power (0805 or larger), or leave the throw out of
  every table of states; on a laid-out board the cure is one term in the gate that enables the amplifier, the same
  refusal in the driver, and the rule in the model the controller is tested against. Show the test failing first:
  asked for sweeps on that throw, the logic sent eight before the change and none after. For each state of each
  switch ask what it connects and what that may dissipate, the unused states too.
  (DroneSAR-C, 2026-12-24; found by a walk of every path, simulated, nothing built)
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

## Antennas, harmonics and regulation

- **Antennas:**
  - A chip or PCB antenna sits at a board edge or corner, with every layer cleared to
    the vendor's keep-out, and the ground plane size the vendor assumed: the ground is
    half the antenna.
  - No metal near it: batteries, screws, shields, cables.
  - A plastic case or a hand pulls the resonance down a few percent (εr 2-3). Design a
    little high and tune down.
  - A custom antenna is simulated with the real stack-up, the board's ground plane and
    the enclosure (openEMS; NEC2 for wire antennas), then measured. FR4's Dk (4.2-4.7)
    and loss tangent (about 0.02) vary from lot to lot.
- **Harmonics:** keep the vendor's low-pass at the PA output, and look at the harmonics
  with a spectrum analyser.
- **Regulatory (US):** a certified module keeps its FCC ID only with its own or its
  listed antennas. A bare-chip radio with a custom antenna is uncertified: FCC §15.23
  lets a hobbyist build up to five, not from a kit and not for sale, for personal use. A
  board that radiates says this in its README.
- **For a transmitter that is not a certified module, find the rule that authorizes the transmission before
  choosing the band, and read the rule's own text.** A drone radar was first planned at 5.8 GHz because a published
  one used it. In the US: the unlicensed rule for field disturbance sensors (47 CFR 15.245) gives 30 MHz there at
  about 75 mW EIRP; ultra-wideband may not operate on an aircraft (15.521); the one unlicensed rule for a radar on a
  drone is 60 to 64 GHz at 20 dBm (15.255, since 2023). The amateur 5 cm band lists the emission (97.305(c)), which
  search summaries made look like the whole answer. The sections themselves add that a one-way transmission needs
  its own authorization (97.111(b), 97.113(b)) and that test emissions are "for brief periods for experimental
  purposes" (97.305(b)): a question for ARRL or the FCC that only fetching the text turned up.
  - Ask the owner what licences he holds at the same time as the band: the answer decides it.
  - The board's repository keeps a page with each rule, how it was read (text, search result, memory) and what is
    unconfirmed (`docs/reference/REGULATORY.md` in DroneSAR).
  (DroneSAR, 2026-12-23; a reading of the rules, not legal advice; nothing has been transmitted.)
- **Buy the dish.** Below 24 GHz a bought reflector beats a home-designed patch array on gain, bandwidth, effort
  and risk. (CostasLink-FMC, 2026-11-25)
- **An antenna's outline is a loop.** A bowtie arm made of tube round the triangle's edge resonates where the
  perimeter is about a wavelength (here 91-98 MHz: 1,164 ohm, zenith gain -3 dBi). Open fans of tubes ring
  like thin dipoles. Either use sheet (perforated is fine) or tie the tubes with cross members so every loop is
  well under a wavelength round; a 7-tube, 4-cross-tube grid matched the sheet within 0.3 dB. (meteor-passive-radar, 2026-12-15)
- **RF over a twisted pair.** Signals on the outside pairs, 1-2 and 7-8, through 1:2 transformers (50 to 100 ohm);
  DC on the middle pairs, 4-5 and 3-6, bypassed at both ends so they guard. In an RJ45 the split 3-6 pair couples
  most to its neighbours (3-6 with 4-5 is about 40 dB at 100 MHz in a plug), and 1-2 with 7-8 least. S/FTP shield
  bonded at both ends, a jack with no magnetics, and a "not Ethernet" label on both ends. Skew between pairs (up to
  45 ns per 100 m by the standard) depends on the maker's twist rates: measure it and calibrate it out. DC between
  two pairs is not harmless to an Ethernet device: its "Bob Smith" 75 ohm terminations join the centre taps, so
  check a port's current before leaving it powered. Amplify before the cable: then 25 m of Cat6A (3.5-5 dB at 54-108 MHz) adds
  about 2 K. (meteor-passive-radar, 2026-12-15)
- **Two slots that feed one patch in two polarizations do not fit under it side by side: check that before solving.** A
  patch over 3 mm of air needs a slot about a fifth of a wavelength long to couple (11 to 12 mm at 5.8 GHz); the patch is
  18 mm. Each slot must lie under the patch, and couples best on the centre line that the other slot's also crosses. Slid
  along themselves until they cleared each other, plain slots reached 3 mm past the patch's edge with their ends 1 mm
  apart: -16 dB from port to port, cross-polarization 17 dB down, and a patch whose size no longer mattered. Dog-bone
  slots (a bar with a cross-bar at each end: 8 mm with 3.5 mm bars did what 12 mm plain did) fit under the patch when
  moved a little off the centre line as well, at the cosine of pi d / L in field; the resonance then followed the patch
  (390 MHz per mm), with 14 dB of return loss over 5 % and 92 % radiated. The ports were still joined at -18 to -20 dB,
  and moving the slots 1 mm farther apart changed that by 0.5 dB: each slot sat off the other polarization's centre line
  and coupled to it through the patch's electric field. **Give the pair a mirror plane**: one slot along the patch's
  centre line, the other across that line (a "T"). The first solve gave -44 dB between the ports and 5 dB less
  cross-polarization, and with the patch board misplaced 0.2 mm across the plane it was still -47 dB. Also from the same
  day: two tuning stubs whose ends came within 0.45 mm joined the ports at -15 dB before the patch did anything; look at
  the coupling far from resonance, where what is left is the feed's own. And arithmetic on a solved impedance, moved from
  the port to the slot along 14 mm of line with a guessed permittivity, had a stub's effect backwards (160 MHz the wrong
  way): put the port's plane at the element, or change one dimension at a time in the solver.
  (DroneSAR, `antenna/sim/element.py`, 2026-12-24; solved, nothing built)
- **Choose an array's size from the feed as well as from the beam.** Three columns of patches gave the asked-for 25 degrees,
  but a feed that splits one to three needs a 106 ohm line 0.22 mm wide on 0.5 mm laminate, at a maker's 20 % of track
  width, and its three paths are equal only by arithmetic. Two and four columns split in two each time: equal by symmetry
  at every frequency, and mirrored pairs cancel each other's cross-polarization. And put the feed lines' loss in the gain
  before choosing the laminate: to eight patches at 5.8 GHz, 2.2 dB on 0.8 mm FR-4 and 0.8 dB on 0.5 mm RO4350B, each
  counted twice in a radar. (DroneSAR, `sim/antenna_plan.py`, 2026-12-24; textbook models)

- **Ask how far the platform leans before choosing an antenna's gain: more elements put a null inside the lean.**
  An antenna for all round the horizon gets its gain by narrowing its beam in height, and a mast on a float leans. One
  pair of slots in a short waveguide: 2.2 dBi upright and still -0.6 dBi in the worst direction at 20 degrees of
  lean. Two pairs: 4.0 dBi upright, -6.1 at 20 degrees. Three pairs: 5.7 dBi and a null. Turn the solved pattern with
  the mast, for every direction of lean and every bearing, and count the polarization that no longer lines up. For
  plus and minus 20 degrees no such antenna can promise more than about 1.7 dBi, whatever it is made of, so the
  shortest one was the right one. The first design had been tuned for gain before anyone asked for the lean.
  (a private radar receiver board, 2026-12-24; simulated, nothing built)

## Latency links and decision thresholds

- **Before choosing a faster host, add up every term of the latency chain for each host, the FPGA's
  sampling included** (CostasLink, Prompt 20, `sim/hosts.py`).  The Icepi Zero's missing 200 Ω
  header resistors save 2 ns over the PYNQ-Z2 only if its inputs sample at 656 Ms/s (GDDRX2); at the
  200 Ms/s its first gateware used, the 5 ns grid gave all of it back and tripled the jitter.  A
  carry-chain TDC (CARRY4, CCU2) beats any sampling grid, on any host, without new hardware.  And
  where a threshold is set by the noise (CFAR), widening the detection filter speeds the rise but
  moves the threshold out: the two nearly cancel, so check before widening.
- **The decision SNR of a zero-IF arm is P / (kTF B), B its baseband noise bandwidth.**
  The I noise is the RF noise of both sidebands, 2B wide, so a sign comparator errs with
  probability Q(√snr), not the textbook Q(√(2 Eb/N0)) with Eb/N0 = snr. CostasLink's
  rates script used the textbook form, and every coherent range was 3 dB optimistic. An
  RF-level simulation (carrier, white noise, ideal mixer, brick-wall B) settles it in ten
  lines.
  The same factor sets what a bench reads. One output of an I/Q demodulator carries 2 kT F G, both sidebands: a bring-up
  plan promised 324 nV/rtHz at the header as "the 2.9 dB noise figure" where 495 is right, and a healthy board would have
  read as 6.6 dB. Its gain is into the data sheet's load as well (ADL5380: 5.8 dB into 450 ohm; 0.9 dB more nearly
  unloaded). (DroneSAR-C, review of 2026-12-24, derived, not measured)
- **A link that idles counts false events per hour, not errors per decision.** Noise
  carries the idle point over a threshold u σ away at Rice's rate, ν0·exp(−u²/2), with
  ν0 ≈ the filter's corner. For one false event an hour at 100 MHz, u = 7.3. A wrong
  message needs only about 3.7 σ, for 1e-4 of the messages sent. Set the idle-side
  threshold from the idle, 7.3 σ out, not halfway to the message. The FPGA finds that
  place by counting each comparator's false events (CFAR, as radar does).
- **For latency, a decision boundary should pass through the idle point, not the
  origin.** The filtered signal moves from the idle point to the message in a straight
  line. A boundary through the idle point, or a threshold set from it, is crossed at a
  fraction of the rise that falls as the SNR rises. A line through the origin (sign(I),
  a phase comparator) is crossed at a fixed fraction whatever the SNR: half the rise for
  a 180° flip. CostasLink's search is `sim/constellations.py`.
- **No receiver decides sooner than t ≥ z²·N0 / P**: the received energy must clear the false-alarm
  threshold z ≈ 7.5 σ (a sequential test at best).  CostasLink's board alone gives 85 ps at the
  bench but 3.1 ns at 3 km; a +20 dB PA makes that 31 ps.  At range, transmitter power is a
  latency knob before bandwidth, and widening the bandwidth speeds a noise-set threshold crossing
  only as 1/√B.  And before buying speed in the radio, find where the time goes: in a responder the
  clocked FPGA path dominates (rev A's decoder ~59 of ~71 ns), and a CML path outside the FPGA is the
  big step (PLAN.md section 19, `sim/latency_roadmap.py`).
- **In a latency link, selectivity costs delay at both ends: about order/(2π·f_c) each.**  To
  slot CostasLink into a WiFi channel, a 4th-order filter at both ends adds ~17 ns for 80 MHz and
  ~33 ns for 40 MHz.  That turns a 2.4 ns path into 20-36 ns.  A one-pole "channel" is cheap but
  rejects the neighbour by only ~7.5 dB.  Get interference immunity from what costs no time:
  directional antennas, the channel choice, gating the receiver to when an event can come, and a
  decoder that wants a settled vector.  Put the idle carrier on the interferer's spectral nulls
  rather than narrowing (PLAN.md section 19, `sim/wifi_channels.py`).
- **Budget the whole chain before buying radio nanoseconds.**
  - In CostasLink's QPV prover, the Pockels driver and cell (25-55 ns) and the photon detector
    (10-60 ns) dwarf a well-made radio path (~25 ns).  The responder's antenna cables count (3.9 ns/m
    each way; 10 m is 78 ns).
  - So the radio should be robust (decide on the first edge, veto with a slower, more sensitive path,
    answer "invalid"), not heroic.
  - Links between trusted nodes need precision, not latency.  A herald can wait in a fibre coil:
    1 km is 4.9 µs for ~0.2 dB.
  - (docs/SYSTEM.md, `sim/system_budget.py`.)
- **A coherent receiver's "RSSI" from an averaging ADC works only when locked.**  On a zero-IF arm,
  unlocked noise and interference average to zero, whatever their power.  If the receiver must ever
  measure the band it is not locked to (an interference survey, a channel choice), give it a detector
  (an RMS or log detector after the channel filter, not a broadband RF one at the input).  Or use what
  CostasLink rev A had to fall back on: window comparators with DAC thresholds and a counter.  Duty
  against threshold is the amplitude distribution, and its probit line gives σ (PLAN.md section 19,
  `survey()`).
- **A transceiver (SERDES) buys throughput and timing resolution, not latency.**  It works in
  words.  Even raw, with its buffers bypassed, a decision waits ~6-10 word clocks (≈ 15-25 ns at
  25 Gb/s, est).  Its CDR wants a running, balanced stream, and 100G Ethernet's RS-FEC adds hundreds
  of ns.  An RFSoC's converters are 90-117 ns from DAC to ADC (QICK).  The fast path is a
  combinational LVDS or CML path; the transceiver is the time-stamper and the verifier's waveform
  source.
- **In free-space optics, pointing is a latency knob, and the terminal's length is latency.**
  - Étendue fixes the detector: d = θ·D/NA.  A photodiode's bandwidth falls with its area, roughly
    10 GHz × (40 µm/d)^1.6.  A steadier beam (a fast steering mirror) permits a smaller, faster
    detector.
  - A refractor's 0.55 m from objective to focus is 1.8 ns each way, more than all the fast
    electronics.  Give the fast path short dedicated apertures.
  - A metre of fibre is 4.9 ns.
  - Never amplify after the modulation with an EDFA: its 5-30 m of doped fibre is 25-150 ns.
    Amplify the CW light before the modulator, or use an SOA.
  - A 1 mm plastic fibre at a 550 mm focus throws a 1.8 mrad beam, which closes only ~100 m
    (PLAN.md section 19, `sim/optics_roadmap.py`).
- **A link's rise time is the transmitter's and the receiver's together.**  CostasLink's
  94 MHz receiver arm rises in 3.9 ns, but the PYNQ's 200 Ω header resistors into about 10 pF
  add 4.4 ns at the transmitter's ladder: 6.6 ns end to end, as if the link were 53 MHz wide
  (`sim/trajectories.py`).  Budget the transmitting pins' RC with the arm, and simulate the jump
  from the idle with every pole in it before choosing thresholds and decision delays.
- **A decision that is not referenced to the signal's own mean turns amplitude into time, in software as well as in
  hardware.** (GPSDO-PYNQ-Z2 and DroneChirp-TXR, 2026-11-24)
  - In hardware, the GPSDO board's self-biased gate crossed 70 mV off a sine's midpoint: 147-231 ps per dB. A replica
    gate, or a differential input whose two legs share one bias node, removes it.
  - In software, a least-squares fit of a known waveform to a one-bit stream needs a constant term. The pod's
    injection fold, fitted without one, read -3.1 ps for a sampler offset of 0.1 sigma. The error scaled with the
    chain's gain; with the constant it was zero.
  - Whenever a fit, a correlator or a threshold sets a time, ask what it does with a DC offset.
- **A cable's dielectric is a latency choice.** Foam coax is 85 to 88 % of c, solid polyethylene 66 %: 45 ns over a
  20 m route, there and back. In a latency loop no cable is chosen by loss alone. (CostasLink-FMC, 2026-11-25)
- **A symbol with several levels cannot be decided on its first threshold crossing.** The wait is the fraction of the
  edge to its last threshold: about 0.3 of the edge for one level, 0.6 for two, 0.8 for three. Rev A's 1 of 8 needed
  7.5 ns after its first comparator on a 12 to 16 ns edge, as that predicts. Fix the edge before adding comparators. (CostasLink-FMC, 2026-11-25)
- **The idle must sit on one of the levels of each axis**, because the carrier loop puts it at Q = 0. Odd numbers of
  levels centre on it; an even number is lopsided and costs the peak power of the next odd one. (CostasLink-FMC, 2026-11-25)
- **Drive a multi-level transmitter with equal-weight lines.** Any step then only adds or removes lines, so skew
  between pins shapes the edge and never passes through a wrong level, which a binary ladder does. (CostasLink-FMC, 2026-11-25)
- **The direction with many levels needs the bandwidth; a direction with two or three messages does not.** Its
  messages are decided at the first crossing of a low threshold, a twentieth of the edge at 40 dB. (CostasLink-FMC, 2026-11-25)
- **Change a link's band at the antenna, not in the radio.** Above 6 GHz the I/Q chips cost four to seven times as
  much and want a laminate JLCPCB makes in two layers. A mixer, an oscillator and amplifiers at the mast reuse the
  whole radio as the intermediate frequency, and that box is the mast amplifier a long cable may need anyway. (CostasLink-FMC, 2026-11-25)
- **For a decision on a multi-level signal, a comparator's dispersion matters more than its delay.** One part's
  delay moves 350 ps with overdrive and another's 5 to 15 ps; a window comparator sees every overdrive from
  millivolts to several steps. (CostasLink-FMC, 2026-11-25)
- **A latency board's copper has a floor: twice the distance from the antenna jacks to the FPGA's connector.** 222 mm
  here, 1.5 ns, however it is divided between RF line and baseband. Work it out before chasing detours, and before
  growing the board. (CostasLink-FMC, 2026-11-26)
- **A sine reference squared by a fast comparator adds jitter that the synthesizer multiplies.** Jitter per edge
  is the comparator's input noise over the slope at the crossing (2 pi f Vpk). A 10 MHz +7 dBm sine halved by a
  50 ohm divider gives 22 mV/ns, so 0.3 mV of noise is 14 ps. Times 580 to a 5.8 GHz carrier, inside an 80 kHz
  loop, that is about 5 to 6 degrees rms: enough to put the outer points of a 5 x 5 grid outside their windows.
  Fast comparators rarely give an input noise. Accept logic levels or +13 dBm, keep the jack's full swing at the
  comparator, and measure the squared output's jitter at bring-up (CostasLink-FMC, docs/TIME_TRANSFER.md).
- **Two-way time transfer cancels only what is reciprocal.** Separate TX and RX antennas, or carriers on two
  frequencies, make reflections non-reciprocal: tens to hundreds of ps indoors with horns. One antenna per
  station (a T/R switch) and one carrier in turn (TDD) cancel them exactly. Time a step by the mean of its rising
  and falling crossings: the walk with level then cancels to first order. (CostasLink-FMC, docs/TIME_TRANSFER.md)
- **A path shared by the transmitter and the local oscillator does not cancel in two-way time transfer.** It is easy to think it does. A delay there makes
  that station's whole clock late: the two-way half difference gets T (1 + fLO/fc) / 2, whichever side of the carrier the oscillator is on. 6 ps in one station's shared amplifiers is
  5.9 ps of clock error at 5575 and 5787.5 MHz. Only what both stations drift alike cancels. Write the signs out for each block before promising picoseconds, and plan a thermometer
  and a warm-one-end test. (RabbitEars, 2026-12-24; found by an outside review, checked by arithmetic, not measured.)
- **Slots taken in turn and simply subtracted are wrong by v x spacing / 2c:** 5 ps at 30 m/s and 100 us. Interpolate both directions to one epoch. (RabbitEars, 2026-12-24.)
- **A limiting receiver needs a separate signal that says "there is a pulse".** A limiter's output is as large on noise as
  on a signal, so samples taken after it cannot show where a pulse starts or ends. Plan a log detector and a fast
  comparator ahead of the limiter from the first block diagram; it was missing here until the schematic was complete and
  routed. (a private radar receiver board, 2026-12-23)
- **Let a pulse detector's threshold follow the pulse's own peak.** With a fixed one, the end of a pulse 50 dB over the
  threshold comes when its tail at last sinks under it: up to 460 ns late, against 25 ns of spread with a Schottky diode from the
  reference node to the log detector's output (negative-going) and 22 kilohm with 47 pF to forget it. (a private radar receiver board, simulated, 2026-12-23)
- **A log detector's output may fall only as fast as its load pulls it.** The AD8319 drives its output one way and has
  1.6 kilohm inside: with 12 pF of traces and comparator inputs that is about 20 ns, not the 6 ns of the table, which holds with 150 ohm.
  Its output falls when the signal RISES, so the start of a pulse is what comes late. Read the condition beside the
  number. (AD8319 data sheet, "Output Interface"; a private radar receiver board, 2026-12-23)
