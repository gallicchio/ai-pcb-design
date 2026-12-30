# Accurate analog

## Accurate analog signals

What counts as accurate analog:
- ADC inputs and DAC outputs;
- references and the thresholds set from them;
- a VCXO's or VCO's tuning voltage, and loop filters;
- high-impedance nodes, summing junctions and high-gain stages;
- anything whose microvolts or picoamps matter.

Name these nets in the design notes, so the rules and gate 33 know which they are.

- **Ground, not a supply plane, under every accurate analog signal** (Jason, 2026-11-04; the same rule as the first under "Ground, supplies and isolation" in `guide/rf/`).
  - **Under what:** each such trace and part, its feedback network, its filter capacitors and its reference.
  - **Which ground:** the plane the ADC, DAC or amplifier measures against.
  - **On a 4-layer board:** route them on L1 over L2. One that must run on L4 gets ground fill on L3 under it, not a supply island (the stack-up in `guide/routing/` puts supplies there).
  - **Supplies:** feed these parts as short patches from their regulator (`guide/routing/`), beside the signal, not under it.
  - **Why, in numbers** (estimates for JLC04161H-7628): a trace couples, through its capacitance, whatever the plane under it carries.
    - 20 mm of 0.2 mm track 0.21 mm over its plane is about 1.6 pF: 100 kΩ at 1 MHz, 1 kΩ at 100 MHz.
    - Over a supply, a 10 kΩ node carries about a tenth of the plane's 1 MHz ripple, and a 100 kΩ node about 70 %.
    - At 100 MHz, a switching converter's edges reach either node almost whole.
    - Over ground, the same capacitance only loads the node; it couples nothing in.
  - **And the return:** the signal's return current runs in the plane under it (`guide/fast-digital/`). Over a supply, it reaches the measuring chip's ground only through the supply's decoupling capacitors, and the supply's noise lies between the signal and its reference.
- **Every amplifier in a converter's path must slew its full swing across the band it is sold for** (ECP5-2ADC-2DAC
  board A, 2026-11-16, REVB 21).  Full-power bandwidth is SR / (2 pi V_peak): the ADC front end's OPA1612 (27 V/us;
  its data sheet's full-power bandwidth 4 MHz at 1 V pk-pk) feeds a 65 MS/s ADC's 32 MHz band.  On the board its step response
  compressed above 150 mV (33 V/us at a 1 V step, measured at 0.25 ns by equivalent-time sampling) and the harmonics
  climbed from -45 dBc at 6 MHz to -26 dBc at 11 MHz.  Check SR against the largest signal at the Nyquist frequency
  for every stage, the low-noise one included; where low noise matters more, say in the design notes what band is
  clean at full scale.
- **Set a converter driver's gain by the source's rails, not by its full-scale signal.** The signal that breaks an input is the overload, and it
  need not lie in the band. A 4 V source was first matched to a 14-bit converter's 2 V with a gain of a half; the source's amplifiers can reach
  +-2.3 V a leg, and the anti-alias filter peaks above the band, which put 2.5 V on a pin rated 1.93 V at the lowest supply. A gain of a quarter
  keeps the worst pin at 1.90 V with no clamp, and cost 0.14 dB of noise, because the converter's own noise lay 20 dB under the source's.
  Compute the pin's extremes with the common mode's tolerance and the filter's largest gain at any frequency the source can make.
  Computed, not measured. (DroneSAR-D `sim/digitizer_frontend.py`, 2026-12-24)
- **Where a finger rests on a sensor, keep the amplifier a finger's width away.** Hertz to Heart reads the pulse by light, and the capacitor into its amplifier stood 5.8 mm from the
  middle of the sensor, with +5 V under the same fingertip. Skin of anything under 67 megohms from 5 V onto a node that hangs on 330k, times a gain of 101, puts the output on
  the rail: 50 nA are enough. A second fresh reader saw it; the schematic, DRC and two reviews had not, for each looks at one part at a time. Every pad of the amplifier now stands 12 mm or
  more from the finger's middle, and the placement script stops if one comes nearer. Solder mask is not a cure to count on: the pads are bare. (2026-12-25, computed, not measured)
  - the analog rails as planes or patches, measured in milliohms, not traces (`guide/routing/`, ECP5 P30);
  - analog apart from digital and switch nodes; aggressors and victims: distance first, then a can (`guide/placement/`);
  - the critical analog lines routed second, right after the ground pour, short, with ground on both sides (the layout order in `guide/routing/`);
  - metal-film resistors for low excess noise and distortion (`guide/parts/`);
  - a Kelvin connection to every current shunt (`guide/power/`);
  - hop a low-impedance or slow net to the other layer, never a high-impedance node (`guide/routing/`, "Threading tracks between pads");
  - never a high-impedance node, a loop filter or a fast node on a monitor mux (`guide/bringup/`).

- **A line smaller than one step of the converter needs dither, and a converter's offset register is a free source of it.** Eight of a 14-bit converter's bits reached the FPGA. A test tone moved the input by a tenth of
  one of those steps, and the receiver's noise by no more, so one record showed it at anything from nothing to twice its size, by where the DC offset stood between two steps. The AD9251 adds a number to its fourteen bits before
  the lower six are dropped (register 0x10): eight records with offsets an eighth of a step apart, and the mean of the eight amplitudes was the line's size to 0.2 %, 40 dB above what was left without the tone.
  Check first how much noise reaches the converter: half a step rms does the same by itself. (CostasLink-FMC `clfmc.py` `faint()`, 2026-12-29; simulated board)

## Op-amps and stability

- **Every op amp's supply range and input common-mode range against the rail it is on**
  (CostasLink, 2026-10-09, Response 9's self-review).  The Costas loop's PI filter and VC stage
  were an OPA2187 on 3.3 V with both inputs at 1.65 V: the part's recommended supply starts at
  4.5 V and its inputs stop 2 V below the rail.  Every number of the loop had been computed and
  asserted; the op amp's own operating conditions had not been read.  The schematic generator
  must assert, for each op amp, rail >= minimum supply and every input's quiescent voltage inside
  the common-mode range, from numbers typed from the datasheet beside the part.
- **A class-B output stage needs diodes in its current limiter** (op-amp board, found in
  simulation before the board was drawn). The 741's limiter (a sense resistor in each emitter and a
  transistor across it that steals the drive) assumes a class-AB stage whose two bases sit a volt
  apart. With the book's bare class-B pair the bases are tied, so while one half conducts the idle
  sense transistor's base sits a Vbe above its collector: the junction conducts, dumps current into
  the drive node that the 12 k pull-down cannot sink, and the negative swing collapsed from -14 V to
  -9 V. A 1N4148 in series with each sense transistor's collector (anode toward the drive node)
  blocks it and costs nothing at the limit, which sits 1.25 V away from OUT. Simulate the limiter
  shorted and swinging, not just at rest; and when a protection circuit is added to a textbook
  circuit, give it its own box on the board and say in it that it is a safety feature.
- **A lesson about budgets**: adding six parts to a finished 100 x 100 mm layout cost a whole
  re-plan of the right-hand third (feed, return, switch, divider, loops) and raised the hop count
  from three to nine. Decide the protection before the floorplan. (op-amp board)
- **A capacitor across the feedback resistor can make a fast amplifier oscillate.** It takes the high-frequency noise gain to
  1 + C(input)/C(feedback), and a decompensated part is not stable there. A THS4541 with 5.1 k and 5.6 pF for a 5.6 MHz low-pass had a noise
  gain of 2.3 dB where its loop reaches -180 degrees with 7 dB of its own gain left: +4.6 dB round the loop. 10 pF across the two inputs
  gave 93 degrees and changed the band by under 0.1 dB. Read the data sheet for "decompensated" and a minimum gain, take gain and phase off
  its curves, and make the sum a build step that reads the values from the circuit. Every level, supply and pin check had passed. (DroneSAR-C,
  2026-12-23, found by an independent review; computed, not measured)
  - **Choose its value by the step and by the gain margin together; the phase margin alone hides the trouble.** On the same amplifier at a gain of 1.8, with 402 ohm
    and 2.3 pF at each summing node: nothing across the 402 ohm gave 29 % of overshoot, 48 degrees and 6.3 dB. 1 pF gave the best step (9 %) and the best phase margin
    (71 degrees) with 2.6 dB of gain margin left. 0.5 pF was fitted: 17 %, 63 degrees, 5.0 dB, about the gain margin of the maker's own gain-of-2 circuit (5.3).
    `sim/baseband.py` stops under 4.5 dB. (CostasLink-FMC, 2026-12-29; computed)
- **Look for instability at more than one DC level.** A class-B output's loop gain is lowest inside its dead band. In
  the model the uncompensated amplifier is quiet with the output at 0 V and oscillates at 10 V p-p with it at 3 V. A
  stability test at rest, or a handbook exercise that says "watch it ring" without saying where the output sits, sees
  half of it. (op-amp board bring-up plan, 2026-11-15)
- **Two channels on one charge-pump rail share its noise, and averaging one against the other does not remove it.** With the inputs shorted at x100, 9 of the 10.4 nV/rtHz in each
  of two OPA1612 preamps was common to both, with lines at 2 and 4 MHz: the LM27761 that makes their -4.2 V switches at 2 MHz. That the rail is the path is inferred, not
  shown. Rev B gives each amplifier 10 ohm and 10 uF of its own in that rail; not yet built. Test it with the inputs shorted and the cross-spectrum. (ECP5-2ADC-2DAC board A, measured 2026-11-18)

## Comparators, level shifting and dividers

- **A comparator has a floor; put it in the budget** (CostasLink, 2026-10-09, Response 6).  A fast
  comparator decides nothing below about twice its offset plus hysteresis (20 mV for a TLV3601).  Refer
  that to the antenna through the chain's gain and compare it with the noise-limited threshold: the
  CostasLink receiver as first drawn was deaf 17 dB above its noise.  Balance the two with RF gain (a
  second gain block is 0.3 ns) and give a sensitive path its own baseband gain; then every range table
  takes the shorter of the noise limit and the floor.
- **An output that drives one way only is held up by its own monitor capacitor.** A log detector's follower (AD8319) can
  push up, but falls only through its internal 1.6 k. A 1 k resistor from there to the 10 nF at a slow ADC held it at
  1.04 V through every pulse, so two detectors compared for "which band is louder" both sat at 1.04 V for strong
  pulses. 10 k in place of 1 k cures it. Read the data sheet's *output interface* paragraph and simulate the two
  levels at the comparator over the whole range of inputs, not at the weakest alone. (a private radar receiver board, 2026-12-23)
- **A divider to the negative rail is a level shift.**  A current amplifier's output centred on 1.65 V reaches 0 V
  through R1 from the output and R2 to -5 V with R2 x 1.65 = R1 x 5 (3.3 k and 10 k): gain 0.75, a 2.5 k source, read at
  an ADC's or a scope's high impedance.  It fitted where a difference amplifier did not. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **A high-ohm divider into a multiplexed ADC needs a buffer: multiply its source resistance by the input's worst leakage.** 1 M
  over 45 k into an ADS7828 (1 uA at most) could read a jack 1 V wrong, and the sampling itself moved it by 0.2 V. A CMOS op amp as a
  follower, 0.1 % resistors for the two that set zero and 10 nF at its input gave +-0.07 V. (BenchRF, found by two outside reviewers,
  2026-12-23; simulated)
- **An ADC ID divider referenced to the ADC's own supply is ratiometric:** choose values so every 1% corner stays at
  least 0.01 inside its window, and reserve future values (and the mirrors for a second family) at once. (GPiBridge rev B, 2026-11-21)
- **Why a differential amplifier stays ahead of single-ended window comparators**: each window compares one leg with
  a DAC's voltage, so the leg's common mode is a threshold error; the amplifier's common-mode loop pins it, where a
  demodulator's own output common mode is loosely specified and drifts. (CostasLink-FMC, 2026-11-26)
- **An AC-coupled Schmitt squarer and a logic source**: 3.3 V logic from a 50 ohm source into a 50 ohm termination is
  1.65 V peak to peak, 0.825 V either side of the bias; against the worst-case window of a 3.3 V Schmitt buffer that
  left 0.10 V. Work the margin at each supply corner with the bias moving with the supply, not all the worst cases at
  once (which gave 0.055 V and is not a real corner). (CostasLink-FMC, 2026-11-26)
- **A comparator with a few mV of hysteresis counts a slow sine twice.** A TLV3501 clock input was exact from 0.3 Vpp at 1 MHz and from 0.03 Vpp at 10 MHz, but read 1.86 MHz
  for 1 MHz at 0.1 Vpp: it needs about 0.3 to 0.9 V/us at the crossing. Give it tens of mV (200 k and 22 pF from output to input, simulated only), or print the least
  input beside the jack. (ECP5-2ADC-2DAC board A, measured 2026-11-17)
- **A hysteresis resistor is a load on the threshold at DC.** It goes from the output, whose two levels average to some voltage of their own, to the divider that sets the threshold: behind a
  TLV3801, whose LVDS output lies about 1.2 V, the threshold was 0.495 of the DAC's voltage less 0.595 V, where the divider alone gives 0.6 of it less 0.976 V. Solve the node with every resistor on it, the output at both levels, and take the mean and the
  difference: the first is the threshold, the second the hysteresis. (ECP5-white-rabbit, 2026-12-26, found in review)
- **A calibration resistor from an FPGA pin to an input keeps loading it.** The pin drives low when it is not in use, so "50 ohm off" was 560 ohm at the jack. Letting the pin go instead puts its clamp on the jack, and its
  capacitance behind the resistor: say in the guide what the jack is, or put a switch there. (ECP5-white-rabbit, 2026-12-26)
- **For an optocoupler, choose the pull-up with the guaranteed transfer ratio at the lamp current you really have,** not with the headline
  figure at 5 mA. The TLP293-4's sheet also guarantees 100 % at 0.5 mA: look for such a row before choosing the part. (a private radio project,
  2026-12-30; from the data sheet)
- **A common-base PNP takes a logic level down to -5 V in 0.14 us, and fails to "off".** Check that the lowered level reaches the next chip's
  threshold over tolerance. (a private radio project, 2026-12-30; computed)
